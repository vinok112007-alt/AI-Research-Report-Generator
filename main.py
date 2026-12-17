import os
from pathlib import Path

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM, TaskOutput

# Load environment variables from .env
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError(
        "GROQ_API_KEY is missing. Copy .env.example to .env "
        "and add your Groq API key."
    )

# Groq model used by both agents
llm = LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0.3,
)

# AGENT 1: Researcher
researcher = Agent(
    role="Research Analyst",
    goal="Research the given topic and collect useful, well-organized information.",
    backstory=(
        "You are a careful research analyst. You organize information into "
        "clear sections and distinguish established facts from uncertainty."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
)


# AGENT 2: Report Writer
writer = Agent(
    role="Professional Report Writer",
    goal="Create a clear and useful report using the research findings.",
    backstory=(
        "You write structured reports in simple, professional English. "
        "You do not invent statistics, quotations, or sources."
    ),
    llm=llm,
    verbose=True,
    allow_delegation=False,
)


# TASK 1: Research the topic
research_task = Task(
    description=(
        "Research the topic: {topic}\n\n"
        "Prepare a structured research brief containing:\n"
        "1. Introduction and background\n"
        "2. Important concepts\n"
        "3. Current uses or applications\n"
        "4. Benefits\n"
        "5. Challenges and limitations\n"
        "6. Future possibilities\n\n"
        "Do not invent exact statistics or citations. If you are uncertain "
        "about a detail, clearly say so."
    ),
    expected_output=(
        "A detailed, well-organized research brief with clear headings "
        "covering all six requested sections."
    ),
    agent=researcher,
)


# GUARDRAIL: Check the report length and basic quality
def validate_report(result: TaskOutput):
    report_text = result.raw.strip()
    word_count = len(report_text.split())

    if word_count < 150:
        return (
            False,
            f"The report is too short ({word_count} words). "
            "Write at least 150 words with useful detail."
        )

    if word_count > 1800:
        return (
            False,
            f"The report is too long ({word_count} words). "
            "Keep it below 1800 words."
        )

    return True, report_text


# CALLBACK: Runs when the writing task completes
def report_completed(output: TaskOutput):
    print("\n[CALLBACK] The report-writing task has completed.")


# TASK 2: Turn the research into a report
writing_task = Task(
    description=(
        "Using the research brief from the previous task, write a complete "
        "report about {topic}.\n\n"
        "Requirements:\n"
        "- Use a clear title and meaningful headings.\n"
        "- Include an introduction, main discussion, benefits, challenges, "
        "future scope, and conclusion.\n"
        "- Use simple, professional English.\n"
        "- Do not add unsupported facts, fake references, or invented numbers.\n"
        "- Aim for approximately 500-800 words."
    ),
    expected_output=(
        "A polished Markdown report about the requested topic, with a title, "
        "headings, detailed explanations, and a conclusion."
    ),
    agent=writer,
    context=[research_task],
    output_file="reports/final_report.md",
    guardrail=validate_report,
    guardrail_max_retries=3,
    callback=report_completed,
)


# CREW: Execute tasks in order
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=True,
)


if __name__ == "__main__":
    topic = input("Enter a topic for your research report: ").strip()

    if not topic:
        print("Topic cannot be empty. Please run the program again.")
    else:
        print(f"\nStarting research on: {topic}\n")
        result = crew.kickoff(inputs={"topic": topic})

        print("\n========== FINAL REPORT ==========\n")
        print(result.raw)
        print("\nReport saved to: reports/final_report.md")
