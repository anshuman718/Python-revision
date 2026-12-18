
import json
import re
import time
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import os

import pandas as pd

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from xml.sax.saxutils import escape

import httpx
import trafilatura
from ddgs import DDGS

def display_banner():
    banner = """
    ==========================================
    |       Data Analysis Report Tool       |
    ==========================================
    """
    print(banner)

display_banner()

def available_options():
    while True:
       d =   """[1] Start New Research   
             [2] View Previous Research   
             [3] Analyse Collected Data  
             [4] Generate Research Report 
             [5] Settings 
             [6] Exit  
      Select an option:"""
       print(d)
    
    
       a = input("Enter your choice (1-6): ").strip()
    
       if a in ['1', '2', '3', '4', '5', '6']:
            return a
       
       else:
            print("Invalid choice. Please select a valid option.")          
    







def search_web(topic, limit):
    print("\nSearching the web...")

    try:
        search_results = DDGS().text(
            topic,
            region="in-en",
            safesearch="moderate",
            max_results=limit,
            backend="auto"
        )

        results = []
        seen_urls = set()

        for item in search_results:
            url = item.get("href", "").strip()

            if url and url not in seen_urls:
                seen_urls.add(url)

                results.append({
                    "title": item.get("title", "Untitled"),
                    "url": url,
                    "snippet": item.get("body", ""),
                    "domain": urlparse(url).netloc
                })

        return results

    except Exception as error:
        print("Search error:", error)
        return []


def extract_page(source):
    url = source["url"]

    try:
        response = httpx.get(
            url,
            timeout=12,
            follow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0 ResearchBot/1.0"}
        )

        response.raise_for_status()

        content = trafilatura.extract(response.text)

        source["content"] = content or ""
        source["extraction_status"] = (
            "Success" if content else "No readable content found"
        )

    except Exception as error:
        source["content"] = ""
        source["extraction_status"] = "Failed: " + str(error)

    return source


def collect_research(topic, sources):
    print("\nCollecting information from webpages...")
    print("This may take a little time.\n")

    completed = []
    total = len(sources)

    with ThreadPoolExecutor(max_workers=6) as executor:

        tasks = {
            executor.submit(extract_page, source): source
            for source in sources
        }

        for number, task in enumerate(as_completed(tasks), start=1):
            result = task.result()
            completed.append(result)

            print(
                f"[{number}/{total}] "
                f"{result['domain']} - "
                f"{result['extraction_status']}"
            )

    return completed


def save_research(topic, data):
    folder = Path("research_data")
    folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    safe_topic = re.sub(r'[^\w-]+', '_', topic)[:50]

    filename = f"{safe_topic}_{timestamp}.json"
    filepath = folder / filename

    research_file = {
        "topic": topic,
        "date": datetime.now().isoformat(),
        "total_sources_found": len(data),
        "successful_extractions": sum(
            1 for item in data
            if item.get("content")
        ),
        "sources": data
    }

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(
            research_file,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nResearch data saved successfully!")
    print("File:", filepath)


def start_new_research():

    print("\n========== NEW RESEARCH ==========")

    topic = input("\nWhat do you want to research? ").strip()

    if not topic:
        print("Research topic cannot be empty.")
        return

    while True:
        try:
            limit = int(input("How many sources? (1-100): "))

            if 1 <= limit <= 100:
                break

            print("Enter a number between 1 and 100.")

        except ValueError:
            print("Please enter a valid number.")

    sources = search_web(topic, limit)

    if not sources:
        print("No search results were returned.")
        return

    print(f"\nFound {len(sources)} unique webpages.")

    research_data = collect_research(topic, sources)

    save_research(topic, research_data)

    successful = sum(
        1 for item in research_data
        if item.get("content")
    )

    print("\n========== RESEARCH COMPLETE ==========")
    print("Topic:", topic)
    print("Sources found:", len(sources))
    print("Pages extracted:", successful)
    print("Pages not extracted:", len(sources) - successful)






# ==========================================
# OPTION 2: VIEW PREVIOUS RESEARCH
# ==========================================

def choose_research():

    folder = "research_data"

    if not os.path.exists(folder):
        print("No research folder found.")
        return None

    files = [f for f in os.listdir(folder) if f.endswith(".json")]

    if not files:
        print("No previous research found.")
        return None

    print("\n========== SAVED RESEARCH ==========")

    for i, filename in enumerate(files, 1):
        print(f"[{i}] {filename}")

    while True:
        choice = input("\nEnter research number (or 0 to go back): ").strip()

        if choice == "0":
            return None

        if choice.isdigit() and 1 <= int(choice) <= len(files):
            filepath = os.path.join(folder, files[int(choice) - 1])

            with open(filepath, "r", encoding="utf-8") as file:
                return json.load(file)

        print("Invalid selection. Try again.")


def view_previous_research():

    research = choose_research()

    if research is None:
        return

    print("\n========== RESEARCH DETAILS ==========")
    print("Topic:", research.get("topic", "Unknown"))
    print("Date:", research.get("date", "Unknown"))
    print("Sources found:", research.get("total_sources_found", 0))
    print("Successful extractions:", research.get("successful_extractions", 0))

    print("\n========== SOURCES ==========")

    for i, source in enumerate(research.get("sources", []), 1):
        print(f"\n{i}. {source.get('title', 'Untitled')}")
        print("Website:", source.get("domain", "Unknown"))
        print("URL:", source.get("url", ""))
        print("Status:", source.get("extraction_status", "Unknown"))
        print("Content preview:", source.get("content", "")[:300])


# ==========================================
# OPTION 3: ANALYSE COLLECTED DATA
# ==========================================

def analyse_collected_data():

    research = choose_research()

    if research is None:
        return

    sources = research.get("sources", [])

    successful = [
        s for s in sources
        if s.get("content", "").strip()
    ]

    failed = len(sources) - len(successful)

    domains = {}

    for source in sources:
        domain = source.get("domain", "Unknown")
        domains[domain] = domains.get(domain, 0) + 1

    total_words = sum(
        len(s.get("content", "").split())
        for s in successful
    )

    print("\n========== DATA ANALYSIS ==========")
    print("Research topic:", research.get("topic", "Unknown"))
    print("Total sources:", len(sources))
    print("Successful extractions:", len(successful))
    print("Failed or empty extractions:", failed)
    print("Total words collected:", total_words)

    if successful:
        print("Average words per successful source:",
              round(total_words / len(successful), 2))

    print("\n========== WEBSITE DISTRIBUTION ==========")

    for domain, count in sorted(
        domains.items(), key=lambda item: item[1], reverse=True
    ):
        print(f"{domain}: {count} source(s)")


# ==========================================
# OPTION 4: GENERATE PDF AND EXCEL REPORTS
# ==========================================

def generate_research_report():

    research = choose_research()

    if research is None:
        return

    topic = research.get("topic", "research")
    safe_topic = "".join(
        c if c.isalnum() else "_"
        for c in topic
    )[:60]

    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    sources = research.get("sources", [])

    # ----- EXCEL REPORT -----

    rows = []

    for source in sources:
        rows.append({
            "Title": source.get("title", ""),
            "Website": source.get("domain", ""),
            "URL": source.get("url", ""),
            "Snippet": source.get("snippet", ""),
            "Extraction Status": source.get("extraction_status", ""),
            "Content": source.get("content", "")
        })

    excel_path = os.path.join(
        "reports", f"{safe_topic}_{timestamp}.xlsx"
    )

    df = pd.DataFrame(rows)
    df.to_excel(excel_path, index=False)

    # ----- PDF REPORT -----

    pdf_path = os.path.join(
        "reports", f"{safe_topic}_{timestamp}.pdf"
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("Research Report", styles["Title"]))
    story.append(Spacer(1, 15))

    story.append(Paragraph(
        "Research Topic: " + escape(str(topic)),
        styles["Heading2"]
    ))

    story.append(Paragraph(
        "Date: " + escape(str(research.get("date", ""))),
        styles["Normal"]
    ))

    story.append(Paragraph(
        "Total sources: " + str(len(sources)),
        styles["Normal"]
    ))

    successful = sum(
        1 for s in sources if s.get("content", "").strip()
    )

    story.append(Paragraph(
        "Successful extractions: " + str(successful),
        styles["Normal"]
    ))

    story.append(Spacer(1, 20))

    for i, source in enumerate(sources, 1):

        title = escape(str(source.get("title", "Untitled")))
        domain = escape(str(source.get("domain", "Unknown")))
        url = escape(str(source.get("url", "")))
        content = escape(
            str(source.get("content") or source.get("snippet", ""))
        )

        story.append(Paragraph(
            f"{i}. {title}",
            styles["Heading3"]
        ))

        story.append(Paragraph(
            "Website: " + domain,
            styles["Normal"]
        ))

        story.append(Paragraph(
            "URL: " + url,
            styles["Normal"]
        ))

        story.append(Spacer(1, 5))

        if content:
            story.append(Paragraph(
                content[:2500],
                styles["BodyText"]
            ))

        story.append(Spacer(1, 15))

    pdf = SimpleDocTemplate(pdf_path)
    pdf.build(story)

    print("\n========== REPORTS CREATED ==========")
    print("Excel report:", excel_path)
    print("PDF report:", pdf_path)


# ==========================================
# OPTION 5: SETTINGS
# ==========================================

def load_settings():

    if os.path.exists("settings.json"):
        with open("settings.json", "r", encoding="utf-8") as file:
            return json.load(file)

    return {"default_sources": 10}


"""def settings_menu():

    settings = load_settings()

    print("\n========== SETTINGS ==========")
    print("Current default source count:",
          settings.get("default_sources", 10))

    while True:
        choice = input(
            "Enter your new default source count (1-100), "
            "or press Enter to keep current: "
        ).strip()

        if choice == "":
            print("Settings unchanged.")
            return

        if choice.isdigit() and 1 <= int(choice) <= 100:
            settings["default_sources"] = int(choice)

            with open("settings.json", "w", encoding="utf-8") as file:
                json.dump(settings, file, indent=4)

            print("Settings saved successfully.")
            return

        print("Please enter a number between 1 and 100.")"""

"""settings = load_settings()
 default_sources = settings.get("default_sources", 10)

source_input = input(
    f"How many sources? (1-100) [{default_sources}]: "
).strip()

limit = int(source_input) if source_input else default_sources"""






while True:
    choice = available_options()

    if choice == "1":
        start_new_research()

    elif choice == "2":
        view_previous_research()

    elif choice == "6":
        break