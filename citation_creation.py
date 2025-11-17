import pandas as pd
import mysql.connector
from langchain_openai import ChatOpenAI

from data_handling import get_curated_login_user_data
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableSequence
api=""

def get_performance_summary(name, df):
    # Define rating brackets
    def interpret_rating(rating):
        if rating >= 4.5:
            return "Exceptional performance"
        elif rating >= 4.0:
            return "Very good performance"
        elif rating >= 3.5:
            return "Good performance"
        elif rating >= 3.0:
            return "Satisfactory performance"
        elif rating >= 2.0:
            return "Needs improvement"
        elif rating >= 1.0:
            return "Poor performance"
        else:
            return "No rating available"

    # Filter the row for the given name
    row = df[df['name'].str.lower() == name.lower()]
    if row.empty:
        return [f"No data found for {name}"]

    row = row.iloc[0]
    summary = []

    # Map each year's rating to a statement
    year_labels = {
        'rating_for_current_year': "Current year",
        'rating_for_last_year': "Last year",
        'rating_for_2nd_last_year': "2nd last year",
        'rating_for_3rd_last_year': "3rd last year",
        'rating_for_4th_last_year': "4th last year",
        'rating_for_5th_last_year': "5th last year"
    }

    for col, label in year_labels.items():
        rating = row[col]
        statement = f"In {label}, their performance was: {interpret_rating(rating)}"
        summary.append(statement)
    summary_text = "\n".join(summary)

    return summary_text

def citation(summary, comments):
    # Join summary list into a single string if needed
    if isinstance(summary, list):
        summary = "\n".join(summary)

    # Define the prompt template
    final_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an HR assistant generating performance citations."),
        ("human", """You will be given performance data for an employee, where numeric ratings are masked using qualitative brackets as follows:

- 4.5 to 5.0 → Exceptional performance  
- 4.0 to 4.49 → Very good performance  
- 3.5 to 3.99 → Good performance  
- 3.0 to 3.49 → Satisfactory performance  
- 2.0 to 2.99 → Needs improvement  
- 1.0 to 1.99 → Poor performance  

Here is the employee's performance data:  
{data}

You will also be provided with manager comments:  
{comments}
If no comments are available, focus solely on interpreting the ratings. Your task is to generate a small citation based on the masked ratings and any available feedback.""")
])

    # Initialize the model
    llm = ChatOpenAI(model="gpt-4.1-mini", api_key=api)

    # Create the chain
    chain = final_prompt | llm

    # Invoke the chain
    response = chain.invoke({
        "data": summary,
        "comments": comments
    })
    return response.content

# df=get_curated_login_user_data(conn)
# summary=get_performance_summary("Anjali Kapoor",df)
# Final_citation=citation(summary,"She is very hardworking but need to focus on teamwork")      
  