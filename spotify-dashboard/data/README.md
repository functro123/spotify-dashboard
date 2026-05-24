# Spotify Listening Trends Dashboard

Analyzed my personal Spotify listening data using 
Python, SQL, and Matplotlib to uncover patterns 
in my music habits.

## Key findings
- My peak listening hours are 9–11am and 8–10pm
- NBA YOUNGBOY dominates with 3x more plays than #2
- I average 47 minutes of music per day

## Tech stack
- Python (Spotipy, Pandas, Matplotlib)
- SQLite + SQL for data querying
- Spotify Web API

## How to run
1. Clone the repo
2. Add your .env credentials
3. Run: python fetch_data.py
4. Run: python visualize.py

## What I learned
Building this project honestly taught me how to connect to a real API and handle live data, which is super different from working with sample datasets like we usually do in class. The most challenging part for me was setting up the authentication flow with Spotify and managing environment variables properly and securely. I learned why keeping API keys out of your code matters — unless you want somebody else to take them. I also learned how to use a .env file to protect sensitive credentials.
On the other side, writing SQL queries against a real database I built myself helped me understand how analysts are actually able to pull and shape data before even visualizing it. If I were to continue this project I would pull more historical data and add a full web interface so anyone could just log in and see their own statistics. I would also add audio features like energy and tempo to do an even deeper analysis on listening mood patterns.
