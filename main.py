from workflow import app


def main():

    topic = input("Enter topic: ")

    result = app.invoke(
        {
            "topic": topic,
            "research_data": [],
            "analysis": "",
            "gaps_found": False,
            "final_report": "",
            "research_rounds": 0,
        },
        config={"recursion_limit": 15},
    )

    print("\n\nFINAL REPORT:\n")
    print(result["final_report"])


if __name__ == "__main__":
    main()