📊  WhatsApp Chat Analyzer

A simple Streamlit app to analyze WhatsApp chat data using Python. It provides useful insights such as message count, emoji usage, word clouds, and activity timelines for individual or group participants.


1. Features

-  Message statistics
-  Monthly/weekly activity timelines
-  Most active days/hours
-  Commonly used words
-  Emoji usage statistics
-  Visualizations (Pie chart, Bar chart, WordCloud)


2. How to Run the App

Step 1: Install Dependencies

If you don’t have the required libraries, install them with: bash
pip install -r requirements.txt
streamlit run app.py


3. WhatsApp_Chat_Analysis/
  ├── app.py              # Streamlit app
  ├── helper.py           # Helper functions for analysis
  ├── preprocessor.py     # Functions to clean and preprocess chat
  ├── stop_hinglish.txt   # Stopwords for Hinglish text
  ├── requirements.txt    # Project dependencies
  └── .gitignore


4. Developed With

  - Python 
  - Pandas 
  - Streamlit 
  - Matplotlib 
  - Emoji 
  - WordCloud

