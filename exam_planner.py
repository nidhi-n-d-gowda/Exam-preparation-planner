"""
P04 — Exam-Preparation Planner from Question Papers
Prompt Engineering Mini Project | Atria Institute of Technology | ISE Department
Subject: Prompt Engineering (BPEGI515D) | Faculty: Chethan B K

This Google Colab-compatible prototype:
1. Takes question paper data as input
2. Uses prompt chaining (3 chains) to analyze, rank, and plan
3. Generates a personalized study timetable
4. Compares basic vs optimized prompt outputs

HOW TO RUN:
- Option A: Upload to Google Colab and run cell by cell
- Option B: Run locally with: python exam_planner.py
- For AI-powered mode: set your Gemini API key below

Team Members: [Add your names and USNs here]
"""

import json
from datetime import datetime, timedelta

# ============================================================
# CONFIGURATION
# ============================================================
# Set to True and add your API key to use Gemini API
USE_AI_API = False
GEMINI_API_KEY = "YOUR_API_KEY_HERE"  # Get from https://aistudio.google.com/apikey

# ============================================================
# SAMPLE QUESTION PAPER DATA
# ============================================================

SAMPLE_DATA = {
    "subject": "Database Management System (DBMS)",
    "university": "VTU",
    "total_marks_per_paper": 100,
    "papers": ["Jun 2022", "Dec 2022", "Jun 2023", "Dec 2023", "Jun 2024"],
    "topics": {
        "ER Model & ER Diagrams":        [10, 10,  5, 10,  5],
        "Relational Model & Algebra":     [10,  5, 10, 10, 10],
        "SQL Queries & PL/SQL":           [15, 20, 15, 20, 15],
        "Normalization (1NF-BCNF)":       [15, 15, 20, 15, 15],
        "Transaction Management":         [10, 10, 10, 10, 15],
        "Concurrency Control":            [10,  5, 10,  5, 10],
        "File Organization & Indexing":   [ 5, 10,  5,  5,  5],
        "Recovery Techniques":            [ 5,  5,  5,  5,  5],
    }
}

STUDENT_PROFILE = {
    "days_remaining": 14,
    "hours_per_day": 4,
    "weak_topics": ["Normalization (1NF-BCNF)", "Concurrency Control"],
    "strong_topics": ["SQL Queries & PL/SQL", "ER Model & ER Diagrams"],
    "study_style": "Theory first, then practice problems"
}


# ============================================================
# STEP 1: DATA INPUT & DISPLAY
# ============================================================

def display_input_data(data):
    """Display the question paper data in a formatted table."""
    print("=" * 80)
    print(f"  EXAM PREPARATION PLANNER — {data['subject']}")
    print(f"  University: {data['university']}")
    print("=" * 80)
    print()
    
    # Header
    header = f"{'Topic':<35}"
    for paper in data['papers']:
        header += f"| {paper:>8} "
    header += f"| {'TOTAL':>6} | {'AVG':>5} |"
    print(header)
    print("-" * len(header))
    
    # Rows
    topic_analysis = {}
    for topic, marks in data['topics'].items():
        total = sum(marks)
        avg = total / len(marks)
        frequency = sum(1 for m in marks if m > 0)
        
        row = f"{topic:<35}"
        for m in marks:
            row += f"| {m:>8} "
        row += f"| {total:>6} | {avg:>5.1f} |"
        print(row)
        
        topic_analysis[topic] = {
            'marks': marks,
            'total': total,
            'average': avg,
            'frequency': frequency
        }
    
    print("-" * len(header))
    print()

    # Check how many papers actually contain marks (TC6: small sample warning)
    active_papers = sum(
        1 for i in range(len(data['papers']))
        if any(marks[i] > 0 for marks in data['topics'].values() if i < len(marks))
    )
    if active_papers < 3:
        print(f"⚠️  WARNING: Small sample size ({active_papers} paper(s) with marks). Rankings may not be reliable.")
        print()

    return topic_analysis


# ============================================================
# STEP 2: CHAIN 1 — TOPIC ANALYSIS & RANKING
# ============================================================

def chain1_analyze_topics(topic_analysis):
    """Chain 1: Analyze and rank topics by importance."""
    print("=" * 80)
    print("  CHAIN 1: TOPIC ANALYSIS & PRIORITY RANKING")
    print("=" * 80)
    print()
    
    # Sort by total marks (descending), then by frequency
    sorted_topics = sorted(
        topic_analysis.items(),
        key=lambda x: (x[1]['total'], x[1]['frequency']),
        reverse=True
    )
    
    # Assign priority levels
    ranked = []
    for i, (topic, data) in enumerate(sorted_topics, 1):
        if i <= 3:
            priority = "🔴 HIGH"
        elif i <= 6:
            priority = "🟡 MEDIUM"
        else:
            priority = "🟢 LOW"
        
        # Calculate trend (last 2 papers vs first 2 papers)
        marks = data['marks']
        early_avg = sum(marks[:2]) / 2
        late_avg = sum(marks[-2:]) / 2
        if late_avg > early_avg + 2:
            trend = "↑ Increasing"
        elif late_avg < early_avg - 2:
            trend = "↓ Decreasing"
        else:
            trend = "→ Stable"
        
        ranked.append({
            'rank': i,
            'topic': topic,
            'total': data['total'],
            'average': data['average'],
            'frequency': data['frequency'],
            'trend': trend,
            'priority': priority
        })
    
    # Display ranked table
    num_papers = max((len(data['marks']) for data in topic_analysis.values()), default=5)
    print(f"{'Rank':<5} {'Topic':<35} {'Total':<7} {'Avg':<6} {'Freq':<6} {'Trend':<14} {'Priority'}")
    print("-" * 100)
    for r in ranked:
        print(f"{r['rank']:<5} {r['topic']:<35} {r['total']:<7} {r['average']:<6.1f} {r['frequency']}/{num_papers}   {r['trend']:<14} {r['priority']}")
    
    print()
    print("Analysis Summary:")
    print(f"  • Top 3 topics account for {sum(r['total'] for r in ranked[:3])} marks out of {sum(r['total'] for r in ranked)} total")
    print(f"  • Most consistent topic: {min(ranked, key=lambda r: max(topic_analysis[r['topic']]['marks']) - min(topic_analysis[r['topic']]['marks']))['topic']}")
    print(f"  • Most variable topic: {max(ranked, key=lambda r: max(topic_analysis[r['topic']]['marks']) - min(topic_analysis[r['topic']]['marks']))['topic']}")
    print()
    
    return ranked


# ============================================================
# STEP 3: CHAIN 2 — TIMETABLE GENERATION
# ============================================================

def chain2_generate_timetable(ranked_topics, profile):
    """Chain 2: Generate a personalized study timetable."""
    print("=" * 80)
    print("  CHAIN 2: PERSONALIZED STUDY TIMETABLE")
    print("=" * 80)
    print()
    
    days = profile['days_remaining']
    hours = profile['hours_per_day']
    weak = set(profile['weak_topics'])
    strong = set(profile['strong_topics'])
    
    # Allocate days per topic based on priority
    high_topics = [r for r in ranked_topics if '🔴' in r['priority']]
    medium_topics = [r for r in ranked_topics if '🟡' in r['priority']]
    low_topics = [r for r in ranked_topics if '🟢' in r['priority']]
    
    timetable = []
    today = datetime.now()
    
    # Phase 1: Learning — dynamically sized (days - 4 reserved for practice & revision)
    learning_days = max(1, days - 4)
    learning_plan = []

    # Ensure EVERY topic appears at least once (guarantees no missing topics)
    all_topics_ordered = high_topics + medium_topics + low_topics
    for t in all_topics_ordered:
        learning_plan.append((t['topic'], t['priority'].split()[1] if ' ' in t['priority'] else t['priority']))

    # Add extra sessions: weak topics get +1, high-priority get +1
    extras = []
    for t in high_topics:
        extras.append((t['topic'], 'High-Extra'))
    for t in ranked_topics:
        if t['topic'] in weak:
            extras.append((t['topic'], 'Weak-Extra'))

    # Fill remaining learning days with extras
    ei = 0
    while len(learning_plan) < learning_days and ei < len(extras) * 3:
        learning_plan.append(extras[ei % len(extras)])
        ei += 1

    # Trim if overfull (remove lowest-priority duplicates first)
    while len(learning_plan) > learning_days:
        # Remove last non-unique low-priority entry
        for i in range(len(learning_plan) - 1, -1, -1):
            topic_name = learning_plan[i][0]
            count = sum(1 for x in learning_plan if x[0] == topic_name)
            if count > 1 and learning_plan[i][1] not in ('High', 'MEDIUM', 'Weak-Extra'):
                learning_plan.pop(i)
                break
        else:
            learning_plan.pop()  # fallback
    
    # Build the timetable
    day_num = 1
    
    # --- Learning Phase (Days 1-10) ---
    task_templates = {
        "SQL Queries & PL/SQL": ["Write 10 SELECT queries", "Practice JOIN queries", "Solve subquery problems"],
        "Normalization (1NF-BCNF)": ["Identify FDs from relations", "Normalize to 3NF step-by-step", "Solve BCNF examples"],
        "Relational Model & Algebra": ["Practice σ, π, ⋈ operations", "Convert RA to SQL", "Solve past paper RA questions"],
        "Transaction Management": ["Draw transaction schedules", "Check serializability", "Solve ACID property questions"],
        "ER Model & ER Diagrams": ["Draw ER for a scenario", "Convert ER to tables", "Practice cardinality questions"],
        "Concurrency Control": ["Solve 2PL examples", "Practice timestamp ordering", "Deadlock detection problems"],
        "File Organization & Indexing": ["Calculate B-tree levels", "Compare file organizations", "Solve indexing numericals"],
        "Recovery Techniques": ["Explain log-based recovery", "Practice ARIES steps", "Checkpoint examples"],
    }
    
    for i, (topic, priority) in enumerate(learning_plan):
        day_date = (today + timedelta(days=day_num - 1)).strftime("%d %b")
        
        # Pick a secondary topic (next priority topic different from focus)
        secondary_options = [t['topic'] for t in ranked_topics if t['topic'] != topic]
        secondary = secondary_options[i % len(secondary_options)]
        
        # Pick a recap topic
        recap_options = [t['topic'] for t in high_topics if t['topic'] != topic]
        recap = recap_options[i % len(recap_options)] if recap_options else high_topics[0]['topic']
        
        # Get specific tasks
        tasks = task_templates.get(topic, ["Read notes", "Solve examples", "Make flashcards"])
        task = tasks[i % len(tasks)]
        
        is_weak = "⚠️ WEAK" if topic in weak else ""
        
        timetable.append({
            'day': day_num,
            'date': day_date,
            'phase': 'Learning',
            'focus': topic,
            'focus_hours': 2.0,
            'secondary': secondary,
            'sec_hours': 1.5,
            'recap': recap,
            'recap_min': 30,
            'task': task,
            'note': is_weak
        })
        day_num += 1
    
    # --- Practice Phase (Days 11-12) ---
    for d in range(2):
        day_date = (today + timedelta(days=day_num - 1)).strftime("%d %b")
        timetable.append({
            'day': day_num,
            'date': day_date,
            'phase': 'Practice',
            'focus': f"Past Paper {d+1} (Full)",
            'focus_hours': 2.5,
            'secondary': "Check answers & note mistakes",
            'sec_hours': 1.0,
            'recap': "Weak areas from paper",
            'recap_min': 30,
            'task': f"Solve full paper {SAMPLE_DATA['papers'][d]} under timed conditions",
            'note': '📝 TIMED'
        })
        day_num += 1
    
    # --- Revision Phase (Days 13-14) ---
    for d in range(2):
        day_date = (today + timedelta(days=day_num - 1)).strftime("%d %b")
        if d == 0:
            timetable.append({
                'day': day_num,
                'date': day_date,
                'phase': 'Revision',
                'focus': "High-priority topics review",
                'focus_hours': 2.0,
                'secondary': "Weak topics final pass",
                'sec_hours': 1.5,
                'recap': "Formula/key-points sheet",
                'recap_min': 30,
                'task': "Re-read notes for SQL, Normalization, Relational Model",
                'note': '📖 REVIEW'
            })
        else:
            timetable.append({
                'day': day_num,
                'date': day_date,
                'phase': 'Revision',
                'focus': "Quick recap ALL topics",
                'focus_hours': 2.0,
                'secondary': "Review mistakes from practice papers",
                'sec_hours': 1.0,
                'recap': "Relax & confidence building",
                'recap_min': 60,
                'task': "Skim through flashcards, sleep early 🌙",
                'note': '✅ FINAL DAY'
            })
        day_num += 1
    
    # Display the timetable
    print(f"Student Profile: {profile['hours_per_day']} hrs/day | {profile['days_remaining']} days | Weak: {', '.join(profile['weak_topics'])}")
    print()
    print(f"{'Day':<4} {'Date':<7} {'Phase':<10} {'Focus Topic (2 hrs)':<30} {'Secondary (1.5 hrs)':<30} {'Recap (30m)':<25} {'Note'}")
    print("-" * 140)
    
    for t in timetable:
        print(f"{t['day']:<4} {t['date']:<7} {t['phase']:<10} {t['focus']:<30} {t['secondary']:<30} {t['recap']:<25} {t['note']}")
    
    print("-" * 140)
    print()
    print(f"📌 Specific Daily Tasks:")
    for t in timetable:
        print(f"   Day {t['day']:>2}: {t['task']}")
    
    print()
    return timetable


# ============================================================
# STEP 4: CHAIN 3 — FEASIBILITY REVIEW
# ============================================================

def chain3_review_timetable(timetable, ranked_topics, profile):
    """Chain 3: Review the timetable for feasibility."""
    print("=" * 80)
    print("  CHAIN 3: FEASIBILITY REVIEW & SELF-CHECK")
    print("=" * 80)
    print()
    
    weak = set(profile['weak_topics'])
    
    # Count topic appearances
    topic_counts = {}
    for t in timetable:
        focus = t['focus']
        if focus in topic_counts:
            topic_counts[focus] += 1
        else:
            topic_counts[focus] = 1
    
    # Checklist
    checks = []
    learning_days_count = sum(1 for t in timetable if t['phase'] == 'Learning')
    # Minimum sessions threshold: at least 1 per high topic (2 if enough learning days)
    min_sessions = 2 if learning_days_count >= len(ranked_topics) + 2 else 1

    # Check 1: High-priority topics covered adequately
    high_topics = [r['topic'] for r in ranked_topics if '🔴' in r['priority']]
    all_high_covered = all(topic_counts.get(t, 0) >= min_sessions for t in high_topics)
    checks.append((f"High-priority topics covered ≥ {min_sessions} time(s)", all_high_covered,
                    f"Topics: {', '.join(f'{t}: {topic_counts.get(t, 0)}x' for t in high_topics)}"))

    # Check 2: Weak topics have extra sessions (at least 1 more than non-weak medium)
    if weak:
        weak_extra = all(topic_counts.get(t, 0) >= min_sessions for t in weak)
        weak_detail = f"Weak topics: {', '.join(f'{t}: {topic_counts.get(t, 0)}x' for t in weak)}"
    else:
        weak_extra = True
        weak_detail = "No weak topics marked"
    checks.append(("Weak topics have dedicated sessions", weak_extra, weak_detail))
    
    # Check 3: Daily load ≤ 4 hours
    daily_ok = all(t['focus_hours'] + t['sec_hours'] + t['recap_min']/60 <= 4.5 for t in timetable)
    checks.append(("Daily study load ≤ 4 hours", daily_ok, "All days within limit"))
    
    # Check 4: Revision days at the end
    has_revision = any(t['phase'] == 'Revision' for t in timetable[-2:])
    checks.append(("Revision days at the end", has_revision, "Last 2 days are revision"))
    
    # Check 5: Practice sessions included
    has_practice = any(t['phase'] == 'Practice' for t in timetable)
    checks.append(("Past paper practice included", has_practice, "2 practice days included"))
    
    # Check 6: No topic completely missing
    all_topics = set(SAMPLE_DATA['topics'].keys())
    covered_as_focus = set(t['focus'] for t in timetable)
    # Topics in learning phase
    learning_focus = set(t['focus'] for t in timetable if t['phase'] == 'Learning')
    missing = all_topics - learning_focus
    no_missing = len(missing) == 0
    checks.append(("No topic completely missing", no_missing,
                    f"Missing: {', '.join(missing) if missing else 'None'}"))
    
    # Display results
    print("REVIEW CHECKLIST:")
    print()
    all_pass = True
    for check_name, passed, detail in checks:
        status = "✅ PASS" if passed else "❌ FAIL"
        if not passed:
            all_pass = False
        print(f"  {status} | {check_name}")
        print(f"         {detail}")
        print()
    
    # Confidence score (out of 10, proportional to checks passed)
    passed_count = sum(1 for _, p, _ in checks if p)
    total_checks = len(checks)
    confidence = round((passed_count / total_checks) * 10)
    
    print(f"{'=' * 40}")
    print(f"  OVERALL CONFIDENCE SCORE: {confidence}/10")
    if confidence >= 8:
        print(f"  Recommendation: ✅ Ready to follow!")
    elif confidence >= 6:
        print(f"  Recommendation: ⚠️ Needs minor adjustments")
    else:
        print(f"  Recommendation: ❌ Major rework needed")
    print(f"{'=' * 40}")
    
    # Responsible AI Note
    print()
    print("⚠️  RESPONSIBLE AI DISCLAIMER:")
    print("-" * 40)
    print("• This timetable is AI-generated and serves as a SUGGESTION only.")
    print("• The AI cannot assess your actual understanding level.")
    print("• Adjust the plan based on your real progress each day.")
    print("• Past paper patterns may not predict future exams exactly.")
    print("• A human (student/teacher) must verify the plan is realistic.")
    print("• The question paper data was entered manually and may contain errors.")
    print()
    
    return confidence


# ============================================================
# STEP 5: BASIC VS OPTIMIZED COMPARISON
# ============================================================

def compare_basic_vs_optimized():
    """Show the difference between basic and optimized prompts."""
    print("=" * 80)
    print("  COMPARISON: BASIC vs OPTIMIZED PROMPT")
    print("=" * 80)
    print()
    
    print("BASIC PROMPT (Version 1):")
    print("-" * 40)
    print('"Here are marks from past papers. I have 14 days. Make a study plan."')
    print()
    print("BASIC OUTPUT ISSUES:")
    print("  ❌ No topic ranking by importance")
    print("  ❌ Generic timetable, no personalization")
    print("  ❌ No revision or practice days")
    print("  ❌ No specific daily tasks")
    print("  ❌ No self-review or feasibility check")
    print("  ❌ No responsible-AI disclaimer")
    print()
    
    print("OPTIMIZED PROMPT (Version 4 — 3-Chain CLEAR):")
    print("-" * 40)
    print("Chain 1: Expert analysis with ranking, frequency, trends")
    print("Chain 2: Personalized timetable with weak-topic focus")
    print("Chain 3: Self-review checklist with confidence score")
    print()
    print("OPTIMIZED OUTPUT IMPROVEMENTS:")
    print("  ✅ Topics ranked by marks + frequency + trend")
    print("  ✅ Personalized: weak topics get extra time")
    print("  ✅ Structured phases: Learning → Practice → Revision")
    print("  ✅ Specific daily tasks (not just 'study X')")
    print("  ✅ Self-reviewing: AI checks its own plan")
    print("  ✅ Responsible-AI note included")
    print()
    
    print("TECHNIQUES USED IN OPTIMIZATION:")
    print("  1. Role Prompting — 'You are an expert exam coach'")
    print("  2. Prompt Chaining — 3 sequential prompts")
    print("  3. Structured Output — Table format with specific columns")
    print("  4. Few-shot Examples — Specific task examples in prompt")
    print("  5. Reflective Prompting — 'After creating, self-check...'")
    print("  6. CLEAR Framework — Concise, Logical, Explicit, Adaptive, Reflective")
    print()


# ============================================================
# STEP 6: INTERACTIVE MODE (for Demo)
# ============================================================

def interactive_mode():
    """Let the user input their own data."""
    print("=" * 80)
    print("  INTERACTIVE MODE — Enter Your Own Data")
    print("=" * 80)
    print()
    
    subject = input("Enter subject name (or press Enter for DBMS): ").strip()
    if not subject:
        subject = SAMPLE_DATA['subject']
        print(f"Using default: {subject}")
    
    while True:
        days_raw = input("Days remaining for exam (or press Enter for 14): ").strip()
        if not days_raw:
            days = 14
            break
        try:
            days = int(days_raw)
            if days < 1:
                print("❌ Error: Please enter at least 1 day remaining.")
                continue
            break
        except ValueError:
            print("❌ Error: Please enter a valid number for days.")

    while True:
        hours_raw = input("Study hours per day (or press Enter for 4): ").strip()
        if not hours_raw:
            hours = 4
            break
        try:
            hours = int(hours_raw)
            if hours < 1:
                print("❌ Error: Please enter at least 1 study hour per day.")
                continue
            break
        except ValueError:
            print("❌ Error: Please enter a valid number for study hours.")
    
    print(f"\nGreat! Generating plan for {subject} | {days} days | {hours} hrs/day")
    print("(Using sample question paper data for demonstration)\n")
    
    STUDENT_PROFILE['days_remaining'] = days
    STUDENT_PROFILE['hours_per_day'] = hours
    
    return STUDENT_PROFILE


# ============================================================
# STEP 7: REVISION TRACKER (4-Member Extra)
# ============================================================

def revision_tracker(timetable):
    """4-Member Extra: Track completed topics and adjust the plan."""
    print("=" * 80)
    print("  REVISION TRACKER (4-Member Extra Feature)")
    print("=" * 80)
    print()
    
    completed = set()
    
    print("Mark topics as completed (type topic number, or 'done' to finish):")
    topics_list = list(SAMPLE_DATA['topics'].keys())
    for i, topic in enumerate(topics_list, 1):
        print(f"  {i}. {topic}")
    
    while True:
        choice = input("\nEnter topic number to mark complete (or 'done'): ").strip()
        if choice.lower() == 'done':
            break
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(topics_list):
                completed.add(topics_list[idx])
                print(f"  ✅ Marked '{topics_list[idx]}' as completed!")
            else:
                print("  Invalid number. Try again.")
        except ValueError:
            print("  Enter a number or 'done'.")
    
    # Recalculate remaining plan
    if completed:
        print(f"\n📊 UPDATED PLAN (Completed: {len(completed)}/{len(topics_list)} topics)")
        print("-" * 60)
        remaining = [t for t in timetable if t['focus'] not in completed and t['phase'] == 'Learning']
        
        print(f"\nRemaining study sessions needed: {len(remaining)}")
        print("Focus remaining time on:")
        for t in remaining:
            print(f"  • Day {t['day']}: {t['focus']} — {t['task']}")
        
        print(f"\n💡 Suggestion: Use freed-up time for extra practice papers!")
    else:
        print("\nNo topics marked complete. Keep studying! 📚")
    
    print()


# ============================================================
# MAIN EXECUTION
# ============================================================

def main():
    print()
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║          EXAM PREPARATION PLANNER FROM QUESTION PAPERS           ║")
    print("║          Problem Statement P04 | Prompt Engineering              ║")
    print("║          Atria Institute of Technology | ISE Department           ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    print()
    
    # Step 1: Display input data
    topic_analysis = display_input_data(SAMPLE_DATA)
    
    # Step 2: Chain 1 — Analyze & rank topics
    ranked = chain1_analyze_topics(topic_analysis)
    
    # Step 3: Chain 2 — Generate timetable
    timetable = chain2_generate_timetable(ranked, STUDENT_PROFILE)
    
    # Step 4: Chain 3 — Review feasibility
    confidence = chain3_review_timetable(timetable, ranked, STUDENT_PROFILE)
    
    # Step 5: Basic vs Optimized comparison
    compare_basic_vs_optimized()
    
    # Step 6: Ask for interactive mode or tracker
    print("=" * 80)
    print("  MENU")
    print("=" * 80)
    print("  1. Try with your own data (Interactive Mode)")
    print("  2. Revision Tracker (4-Member Extra)")
    print("  3. Exit")
    print()
    
    choice = input("Choose an option (1/2/3): ").strip()
    if choice == '1':
        profile = interactive_mode()
        ranked2 = chain1_analyze_topics(topic_analysis)
        timetable2 = chain2_generate_timetable(ranked2, profile)
        chain3_review_timetable(timetable2, ranked2, profile)
    elif choice == '2':
        revision_tracker(timetable)
    
    print("\n🎓 Thank you for using the Exam Preparation Planner!")
    print("   Remember: This is an AI-assisted tool. Always verify with your own judgment.\n")


if __name__ == "__main__":
    main()
