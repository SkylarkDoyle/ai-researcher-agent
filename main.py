from src.graph import app

LOGO = """
    ___    ____   ____                               __               
   /   |  /  _/  / __ \ ___   _____ ___   ____ _ ____/ /_ ___   _____
  / /| |  / /   / /_/ // _ \ / ___// _ \ / __ `// __  // _ \ / ___/
 / ___ |_/ /   / _, _//  __/(__  )/  __// /_/ // /_/ //  __// /    
/_/  |_/___/  /_/ |_| \___//____/ \___/ \__,_/ \__,_/ \___//_/     
"""

def run_research():
    print(LOGO)
    print("Welcome to the AI Research Assistant!")

    while True:
        topic = input("\n[?] What would you like to research? (or 'exit'):").strip()

        if topic.lower() in ["exit", "quit"]:
            break

        # Setup the initial state
        inputs = {
            "topic": topic,
            "queries": [],
            "research_notes": [],
            "sources": [],
            "report": "",
            "iteration_count": 0,
        }
        final_report = ""
        try:
            for output in app.stream(inputs):
                for node_name, values in output.items():
                    print(f"\n[INFO] {node_name.capitalize()} node completed.")
                    if "sources" in values:
                        print(f"Found {len(values['sources'])} sources so far.")

                    if node_name == "writer":
                        final_report = values.get("report", "")
            
            print("\n" + "="*50)
            # Output the result
            print("FINAL REPORT")
            print("="*50)
            print(final_report)

            # Save to a file
            with open("research_report.md", "w") as f:
                f.write(final_report)

        except Exception as e:
            print(f"\n[!] Error during research: {e}")
            print("Don't worry, the session is still active. Try again!")


if __name__ == "__main__":
    run_research()
