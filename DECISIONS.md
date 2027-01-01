Decision Log - Week 1
Week 1: Data Science Fundamentals & AI Verification

What is this project?
This repository documents my first week learning Data Science and AI. My main goal was not just to write code, but to learn how to verify code written by AI and make intentional decisions about messy data.

The Core Project: Age vs Salary Analysis
[I had a small list of people's ages and salaries, but one person's age was missing. Instead of guessing, I wrote a set of strict instructions for the computer to find the exact middle age of the group and use that to fill in the blank. Then, I asked the computer to draw a dot-to-dot map showing how salary goes up as people get older.]

How to run this code
If you want to see the chart for yourself, you will need:
1. Python installed on your computer.
2. Two libraries installed: `pandas` and `matplotlib` (you can install them by typing `pip install pandas matplotlib` in your terminal).
3. Run the file named `day4_chart.py` located in the `Day3_Pandas` folder.

What I learned this week
- AI is incredibly fast, but it often forgets to check for "edge cases" like empty lists or missing data.
- Writing a strict "specification" (a step-by-step rulebook) for the AI produces much better results than just asking it to "make a graph".
- [I learned the importance of writing clean, clear comments and documentation. My goal is to write code that is so easy to read that anyone even someone who didn't write it can easily follow my thought process.]


- Date: 29/11/2026
- Problem: I needed to write a Python function to calculate the average of a list of numbers.
- Options considered: I could have just copied the AI's code directly, or I could write it myself and add safety checks.
- Decision made: I chose to write it myself and add an `if` statement to check if the list is empty (`len(numbers) == 0`). 
- Lesson learned: AI often forgets "edge cases" like empty lists. If I hadn't checked, the code would have tried to divide by zero and crashed.
  Verifying the logic before running the code is essential.

- Date: 01/12/2026
- Problem: I needed to calculate the average age from a dataset that had a missing value.
- Options considered: I could have manually deleted the blank row in Excel, or I could let the Python library handle it.
- Decision made: I let Pandas handle it using its default `.mean()` function. 
- Lesson learned: I verified the result by doing the maths on paper first (32.5). I learned that Pandas automatically ignores missing values (`skipna=True`). If I hadn't checked the manual maths, I wouldn't have known if the library was lying to me or handling the blank space correctly.

- Date: 03/12/2026
- Problem: Generate an Age vs Salary scatter plot from messy data without letting the AI make silent, bad assumptions about the missing value.
- Options considered: (a) Ask the AI vaguely to "make a graph"; (b) write a strict 4-step specification dictating the median fill and exact libraries.
- Decision made: Option (b). I wrote spec_chart.txt forcing a median (not mean) fill and named the libraries explicitly.
- Lesson learned: The spec worked — the ghost point landed at 32.5/60000, and I verified the median by hand ((30+35)/2). I also noticed the imputed point sits off-trend, which taught me that column-wise median fill ignores relationships between columns. A better method would predict age from salary. Verification isn't just "does it run" — it's "does the result make sense."

- Date: 04/12/2026
- Problem: I needed to explain my technical project to someone who doesn't code, and create a README that makes my GitHub portfolio look professional.
- Options considered: I could just list the Python libraries I used, or I could use the Feynman technique to explain the actual problem I solved.
- Decision made: I chose to write the README using plain English, avoiding jargon like 'Pandas' or 'Median', so that a non-technical recruiter or friend could understand my thought process.
- Lesson learned: Writing a good README is harder than writing the code itself. It forces you to truly understand the "why" behind your project, not just the "how". Clear communication is what makes a project usable by others.

- Date: 05/12/2026
- Problem: My Day 2 code worked, but it wasn't written to professional industry standards. It lacked documentation and robust error handling.
- Options considered: I could have left it as it was since it worked, or I could ask an AI to audit it and refactor the code.
- Decision made: I asked the AI to audit the code. I accepted its suggestions to add a Docstring, Type Hints, and better error handling (ValueError), because I verified that these changes make the code safer and easier for other humans to read.
- Lesson learned: Refactoring is about writing code for humans, not just computers. AI is a great tool for auditing your own work, but I had to manually apply the changes to truly understand how Docstrings and Type Hints work.

Week 1 Retrospective
- Date: 06/12/2026
- Frustrations: Feeling overwhelmed by the lack of experience with so many new topics and concepts at once. I realised that to fix this, I need to create proper, clear notes so that readers (and my future self) can easily understand these new ideas.
- Breakthroughs: Understanding that the code is just a translation of logic. Once I understood the correct underlying concepts, I was able to write the right code and get the correct results. The concept must come before the syntax.
- Advice to my Day 1 self: Do not panic when you see a new word or concept. Break it down, write plain-English notes for it, and focus on understanding the logic before you worry about the code.
- Goal for Week 2: I want to learn how to analyse a larger, real-world dataset and build a more complex data pipeline.

Week 2
Date: 07/12/2026
Problem: I wanted to start a real-world "Learning in Public" project using modern tools, rather than just using standard toy datasets. During execution, I hit a UnicodeEncodeError because the Windows console could not print special characters from the CSV file.
Options considered: I could have used Pandas and a simple CSV, or I could use Polars and Streamlit with real Transport for London (TfL) data. For the error, I could have ignored it or forced Python to use a modern encoding standard.
Decision made: I chose the TfL data and Polars. To fix the encoding crash, I imported the sys library and forced the standard output to use UTF-8 (sys.stdout.reconfigure(encoding='utf-8')).
Lesson learned: Real-world data and real-world environments (like Windows terminals) are messy. Learning to debug environment-specific errors like UTF-8 encoding is just as important as writing the data analysis code itself. Polars is incredibly fast and its syntax is very clean.

Date: 08/12/2026
Problem: I initially planned to build a geographical map of Tube stations. However, the CSV file I downloaded contained Lift Outages data instead of Latitude/Longitude coordinates, causing my map code to crash.
Options considered: I could have spent hours searching for the exact original file, or I could adapt my project to use the data I actually had.
Decision made: I pivoted to build a Lift Reliability Dashboard. I also had to perform data cleaning because the 'Minutes OOS' column contained commas, forcing Polars to read it as text. I used Polars string replacement and casting to convert it to integers.
Lesson learned: Real-world data is rarely perfect. Instead of giving up when the data structure is unexpected, I adapted the project. I also learned that numbers formatted with commas (like 36,706) must be cleaned and cast to integers before a computer can do maths on them.

Date: 09/12/2026
Problem: I received a NameError because I accidentally removed the line that loads the CSV file into the 'df' variable while updating the data cleaning logic.
Options considered: I could have just added the missing line back, or I could rewrite the whole script to ensure the logical flow was perfect.
Decision made: I rewrote the script to ensure the data loading, cleaning, visualisation, and interactivity were all in the correct order.
Lesson learned: Python reads code from top to bottom. A variable must always be defined before it is used. Keeping a clean, logical structure in my scripts prevents these simple but frustrating errors.

Date: 10/12/2026
Problem: I had built a functional dashboard, but it was sitting hidden on my hard drive. I needed to document it professionally and share it to build my public portfolio.
Options considered: I could just post a screenshot on social media, or I could write a professional README and a "Learning in Public" LinkedIn post that highlights my debugging process.
Decision made: I chose to write a detailed README explaining the pivots and bugs, and drafted a LinkedIn post that focuses on the problem-solving journey rather than just the final code.
Lesson learned: "Learning in Public" is not about showing off perfect code; it is about showing how you think when things go wrong. Documenting the bugs (like the UTF-8 error and the wrong dataset) makes the project much more impressive to recruiters than a flawless script.

- Date: 11/12/2026
- Problem: I needed to deploy my TfL Lift Reliability Dashboard to the internet using Streamlit Community Cloud, but the deployment kept failing with "This branch does not exist" and "This file does not exist" errors. My GitHub repository was empty because the terminal push commands were not completing.
- Options considered: I could have kept fighting with the Git terminal commands, or I could bypass the terminal entirely and upload the files directly through the GitHub web interface.
- Decision made: I switched to the web upload method. I also created a requirements.txt file listing polars and streamlit, because without it Streamlit's servers would not know which libraries to install and the app would crash. I then connected the repository to Streamlit Cloud and deployed.
- Lesson learned: Deployment is a completely different skill from coding. I learned three critical things. First, a live app needs a requirements.txt file so the hosting platform knows what to install. Second, when a tool (the terminal) is blocking progress, there is often a simpler path (the web interface), and knowing when to switch is good engineering judgment. Third, the "branch does not exist" error was never a Streamlit problem. It was a signal that my code had not actually reached GitHub yet. Reading errors as clues, not just as failures, is what separates debugging from guessing. My dashboard is now public and shareable.

- Date: 12/12/2026
- Problem: I wanted to upgrade my TfL dashboard from descriptive (showing what already happened) to predictive (forecasting downtime), turning it into a genuine AI project.
- Options considered: I could have used a complex neural network, or a simple, interpretable Linear Regression that predicts minutes out of service from the number of outages.
- Decision made: I chose Linear Regression via scikit-learn. I treated the number of outages as the feature and the minutes out of service as the target, trained the model on the cleaned data, and exposed it through an interactive slider so a user can enter a hypothetical outage count and instantly see the predicted downtime. I also removed rows with missing values first, because the model cannot learn from blanks.
- Lesson learned: Two big takeaways. First, machine learning does not need to be complicated to be useful; a single straight line drawn through the data gave immediate, explainable predictions. Second, and more importantly, I hit a ModuleNotFoundError for sklearn on my laptop even though the cloud deployment worked. I realised my local machine and the Streamlit server are two separate computers. I had to run pip install scikit-learn locally AND list scikit-learn in requirements.txt for the cloud. A dependency must be declared in both places, or one of the two environments breaks. That distinction between my machine and production is something I had never thought about before.

- Date: 13/12/2026
- Problem: I had built a live, AI-powered dashboard, but it was not effectively communicating my skills to potential recruiters or my network.
- Options considered: I could just list the libraries I used on my CV, or I could write a professional project description that highlights my problem-solving, pivoting, and deployment skills.
- Decision made: I wrote a CV entry focusing on the "So What?" factor (the impact of the project), updated my LinkedIn post to share my full learning journey, and pinned my repositories on GitHub.
- Lesson learned: Building the code is only half the job. Communicating the value of the code is what gets you hired. "Learning in Public" is not just about posting code; it is about showing your resilience, your ability to pivot when data is wrong, and your understanding of how local and cloud environments differ. I am now ready for the next phase of my journey.

## 29/12/2026 — Week 1
- Decision: Let Git auto-merge after deleting files in the browser.
- Why: I edited on GitHub web AND locally, so the histories diverged.
- Outcome: Merge commit created automatically; nothing lost.

## 2027-01-01 — Week 2: Full-stack habit tracker MVP
- Decision: Stack = React (Vite) + FastAPI + SQLite; deployed locally first.
- Why: Python backend aligns with my DS/AI degree and future ML integration.
- Debugs solved: PATH (uvicorn/npm), PowerShell Execution Policy (RemoteSigned), CORS (allow localhost:5173).
- Dogfooding: Tracking my own DS/AI study habits, the product eats its own dog food.
