from analyzer import IPLAnalyzer

def main():
    try:
        analyzer = IPLAnalyzer("data/matches.csv")
    except FileNotFoundError:
        print("Dataset not found: place matches.csv inside the data/ folder.")
        return
    except Exception as exc:
        print(f"Could not load dataset: {exc}")
        return

    while True:
        print("""
===== IPL MATCH ANALYZER =====
1. Dataset overview
2. Team performance
3. Toss analysis
4. Venue analysis
5. Top Player of the Match winners
6. Head-to-head record
7. Show charts
8. Save report
0. Exit
""")
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                analyzer.dataset_overview()
            elif choice == "2":
                print(analyzer.team_performance().to_string(index=False))
            elif choice == "3":
                analyzer.toss_analysis()
            elif choice == "4":
                venue = input("Enter venue name: ").strip()
                analyzer.venue_analysis(venue)
            elif choice == "5":
                print(analyzer.top_player_awards().to_string(index=False))
            elif choice == "6":
                team1 = input("Enter first team: ").strip()
                team2 = input("Enter second team: ").strip()
                analyzer.head_to_head(team1, team2)
            elif choice == "7":
                analyzer.create_charts()
            elif choice == "8":
                filename = input("Enter file name (e.g. summary.txt): ").strip()
                if filename:
                    print(analyzer.save_report(filename))
                else:
                    print("File name cannot be empty.")
            elif choice == "0":
                print("Thank you for using IPL Match Analyzer.")
                break
            else:
                print("Invalid input. Please enter a number from 0 to 8.")
        except ValueError as exc:
            print(exc)
        except Exception as exc:
            print(f"An error occurred: {exc}")

if __name__ == "__main__":
    main()
