
"""W1D5: Three-agent sequential CrewAI workflow using a local mock LLM."""

from pathlib import Path

import pandas as pd
import crewai
from crewai import Agent, Crew, Process, Task
from crewai.llms.base_llm import BaseLLM


# --------------------------------------------------
# 1. Paths and environment verification
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "day4" / "crewai_full_data.csv"
RESULTS_DIR = PROJECT_ROOT / "results"

EXPECTED_CREWAI_VERSION = "1.15.32"


# --------------------------------------------------
# 2. Custom deterministic mock LLM
# --------------------------------------------------

class DatasetMockLLM(BaseLLM):
    """Return deterministic, dataset-based responses."""

    def __init__(self, summary):
        super().__init__(
            model="local-deterministic-mock",
            provider="mock",
            temperature=0.0,
        )
        self.summary = summary

    def call(
        self,
        messages,
        tools=None,
        callbacks=None,
        available_functions=None,
        from_task=None,
        from_agent=None,
        response_model=None,
    ):
        task_description = (
            getattr(from_task, "description", "") or ""
        ).lower()

        if task_description.startswith("research task"):
            rows = self.summary["top_categories"]

            details = "\n".join(
                f"- {row['Category']}: "
                f"₹{row['Total_Order_Value']:,.2f}"
                for row in rows
            )

            return (
                "RESEARCH FINDINGS\n"
                "Top three product categories by calculated order value:\n"
                f"{details}\n"
                "Values are calculated using quantity multiplied by unit price."
            )

        if task_description.startswith("analysis task"):
            rows = self.summary["top_cities"]

            details = "\n".join(
                f"- {row['City']}: "
                f"₹{row['Total_Order_Value']:,.2f}"
                for row in rows
            )

            return (
                "ANALYSIS RESULTS\n"
                f"- Records analysed: {self.summary['records']}\n"
                f"- Total calculated order value: "
                f"₹{self.summary['total_order_value']:,.2f}\n"
                f"- Average calculated order value: "
                f"₹{self.summary['average_order_value']:,.2f}\n"
                f"- Total quantity: {self.summary['total_quantity']}\n"
                f"Top cities:\n{details}"
            )

        if task_description.startswith("report task"):
            categories = ", ".join(
                row["Category"]
                for row in self.summary["top_categories"]
            )

            return (
                "W1D5 EXECUTIVE SUMMARY\n\n"
                f"Dataset: {self.summary['records']} order records.\n"
                f"Total calculated order value: "
                f"₹{self.summary['total_order_value']:,.2f}.\n"
                f"Average calculated order value: "
                f"₹{self.summary['average_order_value']:,.2f}.\n"
                f"Total quantity: {self.summary['total_quantity']}.\n\n"
                f"Leading categories: {categories}.\n\n"
                "The Researcher identified leading categories, "
                "the Analyst calculated business KPIs, and "
                "the Writer prepared this report.\n\n"
                "Note: This is a deterministic mock-LLM demonstration, "
                "not a live AI-generated analysis. Order value is calculated "
                "as quantity multiplied by unit price."
            )

        return "Mock LLM: task completed. No external API was called."


# --------------------------------------------------
# 3. Main workflow
# --------------------------------------------------

def main():
    """Load data, run the three-agent crew, and save results."""

    # Verify CrewAI version
    if crewai.__version__ != EXPECTED_CREWAI_VERSION:
        raise RuntimeError(
            f"Expected CrewAI {EXPECTED_CREWAI_VERSION}, "
            f"but found {crewai.__version__}."
        )

    # Verify dataset
    if not DATA_PATH.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    print("\nLoading Day 4 dataset...")

    df = pd.read_csv(DATA_PATH)

    # Validate required columns
    required_columns = {
        "Quantity",
        "Category",
        "City",
        "Order_Value",
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Dataset is missing required columns: {missing_columns}"
        )

    # Convert numeric columns
    df["Order_Value"] = pd.to_numeric(
        df["Order_Value"], errors="coerce"
    )

    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    # Clean invalid records
    df = df.dropna(
        subset=[
            "Order_Value",
            "Quantity",
            "Category",
            "City",
        ]
    )

    if df.empty:
        raise ValueError(
            "No valid records remain after data cleaning."
        )

    # Calculate business metrics
    total_order_value = float(df["Order_Value"].sum())
    average_order_value = float(df["Order_Value"].mean())
    total_quantity = int(df["Quantity"].sum())

    # Category analysis
    category_summary = (
        df.groupby("Category", as_index=False)
        .agg(
            Total_Order_Value=("Order_Value", "sum"),
            Total_Quantity=("Quantity", "sum"),
        )
        .sort_values(
            "Total_Order_Value",
            ascending=False,
        )
    )

    # City analysis
    city_summary = (
        df.groupby("City", as_index=False)
        .agg(
            Total_Order_Value=("Order_Value", "sum")
        )
        .sort_values(
            "Total_Order_Value",
            ascending=False,
        )
    )

    # Prepare summary for agents
    safe_summary = {
        "records": len(df),
        "total_order_value": total_order_value,
        "average_order_value": average_order_value,
        "total_quantity": total_quantity,
        "top_categories": category_summary.head(3).to_dict(
            orient="records"
        ),
        "top_cities": city_summary.head(3).to_dict(
            orient="records"
        ),
    }

    mock_llm = DatasetMockLLM(safe_summary)

    # --------------------------------------------------
    # 4. Create three agents
    # --------------------------------------------------

    researcher = Agent(
        role="Retail Market Researcher",
        goal="Identify the leading product categories from dataset metrics.",
        backstory="You specialise in retail market research.",
        llm=mock_llm,
        verbose=True,
        allow_delegation=False,
    )

    analyst = Agent(
        role="Retail Data Analyst",
        goal="Validate business KPIs and compare city performance.",
        backstory="You convert business metrics into clear insights.",
        llm=mock_llm,
        verbose=True,
        allow_delegation=False,
    )

    writer = Agent(
        role="Business Report Writer",
        goal="Prepare a concise executive summary from the analysis.",
        backstory="You communicate analytical findings clearly.",
        llm=mock_llm,
        verbose=True,
        allow_delegation=False,
    )

    # --------------------------------------------------
    # 5. Create three sequential tasks
    # --------------------------------------------------

    research_task = Task(
        description=(
            "RESEARCH TASK: Review the supplied aggregated dataset metrics. "
            "Identify the top three product categories by calculated order value."
        ),
        expected_output=(
            "A list of the top three categories and their values."
        ),
        agent=researcher,
    )

    analysis_task = Task(
        description=(
            "ANALYSIS TASK: Validate the dataset KPIs and identify "
            "the top three cities by calculated order value."
        ),
        expected_output=(
            "A concise KPI summary and city comparison."
        ),
        agent=analyst,
        context=[research_task],
    )

    report_task = Task(
        description=(
            "REPORT TASK: Prepare a concise executive report using "
            "the research findings and analysis results."
        ),
        expected_output=(
            "A business-ready Markdown executive summary."
        ),
        agent=writer,
        context=[research_task, analysis_task],
    )

    # --------------------------------------------------
    # 6. Create sequential Crew
    # --------------------------------------------------

    crew = Crew(
        agents=[
            researcher,
            analyst,
            writer,
        ],
        tasks=[
            research_task,
            analysis_task,
            report_task,
        ],
        process=Process.sequential,
        verbose=True,
    )

    print("\n" + "=" * 60)
    print("W1D5 - THREE-AGENT CREWAI WORKFLOW")
    print("=" * 60)

    print("Dataset records:", len(df))
    print("Execution mode: Local deterministic mock LLM")
    print("External API calls: None")

    # Execute workflow
    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("FINAL CREW REPORT")
    print("=" * 60)

    print(result)

    # --------------------------------------------------
    # 7. Save CSV results
    # --------------------------------------------------

    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_rows = [
        {
            "stage": "Researcher",
            "output": research_task.output.raw,
        },
        {
            "stage": "Analyst",
            "output": analysis_task.output.raw,
        },
        {
            "stage": "Writer",
            "output": report_task.output.raw,
        },
    ]

    output_df = pd.DataFrame(output_rows)

    csv_path = RESULTS_DIR / "week1_results.csv"

    output_df.to_csv(
        csv_path,
        index=False,
        encoding="utf-8",
    )

    # --------------------------------------------------
    # 8. Generate formatted Markdown report
    # --------------------------------------------------

    category_details = "\n".join(
        f"- {row['Category']}: "
        f"₹{row['Total_Order_Value']:,.2f}"
        for row in safe_summary["top_categories"]
    )

    city_details = "\n".join(
        f"- {row['City']}: "
        f"₹{row['Total_Order_Value']:,.2f}"
        for row in safe_summary["top_cities"]
    )

    report_content = f"""# W1D5 Executive Summary

## Dataset Overview

- Total records analysed: {len(df):,}
- Total quantity: {total_quantity:,}

## Key Business Metrics

- Total calculated order value: ₹{total_order_value:,.2f}
- Average calculated order value: ₹{average_order_value:,.2f}

## Leading Product Categories

{category_details}

## Top Cities

{city_details}

## Multi-Agent Workflow

1. **Researcher:** Identified the leading product categories.
2. **Analyst:** Calculated business KPIs and compared city performance.
3. **Writer:** Prepared the executive summary.

## Methodology and Limitations

This workflow uses a local deterministic mock LLM to demonstrate
CrewAI agent orchestration. It is not live AI-generated analysis.

Calculated order value = Quantity × Unit Price.

It is not verified actual revenue and excludes discounts, taxes,
and shipping.

## Conclusion

The three-agent sequential CrewAI workflow successfully processed
the Day 4 retail dataset and generated structured business insights.
"""

    report_path = RESULTS_DIR / "week1_report.md"

    report_path.write_text(
        report_content,
        encoding="utf-8",
    )

    # --------------------------------------------------
    # 9. Final status
    # --------------------------------------------------

    print("\nSaved successfully:")
    print(csv_path)
    print(report_path)

    print("\nW1D5 workflow completed successfully.")


# --------------------------------------------------
# 10. Safe execution entry point
# --------------------------------------------------

if __name__ == "__main__":
    try:
        main()

    except FileNotFoundError as error:
        print(f"\nDATASET ERROR: {error}")
        raise SystemExit(1)

    except (ValueError, RuntimeError) as error:
        print(f"\nVALIDATION ERROR: {error}")
        raise SystemExit(1)

    except Exception as error:
        print(f"\nWORKFLOW ERROR: {error}")
        raise SystemExit(1)
