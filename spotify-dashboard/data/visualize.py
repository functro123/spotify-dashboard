import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import sqlite3
import pandas as pd

# ---- Global style settings ----
plt.rcParams['font.family'] = 'monospace'
plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.titlepad'] = 15
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9
plt.rcParams['figure.titlesize'] = 20
plt.rcParams['figure.titleweight'] = 'bold'

GREEN = '#1DB954'
BG = '#1a1a1a'
TEXT = '#ffffff'

conn = sqlite3.connect('data/spotify.db')

top_artists = pd.read_sql_query("""
    SELECT artist, COUNT(*) as play_count FROM plays
    GROUP BY artist ORDER BY play_count DESC LIMIT 10
""", conn)

by_hour = pd.read_sql_query("""
    SELECT CAST(strftime('%H', played_at) AS INTEGER) as hour,
    COUNT(*) as plays FROM plays GROUP BY hour ORDER BY hour
""", conn)

by_day = pd.read_sql_query("""
    SELECT strftime('%Y-%m-%d', played_at) as date,
    SUM(duration_ms)/60000 as minutes FROM plays GROUP BY date
""", conn)

conn.close()

fig = plt.figure(figsize=(14, 10), facecolor='#0d0d0d')
gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.3)

# Chart 1: Top Artists
ax1 = fig.add_subplot(gs[0, 0])
ax1.set_facecolor(BG)
ax1.barh(top_artists['artist'][::-1],
         top_artists['play_count'][::-1], color=GREEN)
ax1.set_title('Top artists', color=TEXT, fontsize=13, pad=12)
ax1.tick_params(colors=TEXT, labelsize=9)
for spine in ax1.spines.values():
    spine.set_visible(False)

# Chart 2: Listening by hour
ax2 = fig.add_subplot(gs[0, 1])
ax2.set_facecolor(BG)
ax2.fill_between(by_hour['hour'], by_hour['plays'],
                 color=GREEN, alpha=0.7)
ax2.plot(by_hour['hour'], by_hour['plays'], color=GREEN, linewidth=2)
ax2.set_title('When you listen', color=TEXT, fontsize=13, pad=12)
ax2.tick_params(colors=TEXT, labelsize=9)
for spine in ax2.spines.values():
    spine.set_visible(False)

# Chart 3: Daily minutes
ax3 = fig.add_subplot(gs[1, :])
ax3.set_facecolor(BG)
ax3.bar(range(len(by_day)), by_day['minutes'], color=GREEN, alpha=0.85)
ax3.set_title('Minutes listened per day', color=TEXT, fontsize=13, pad=12)
ax3.set_xticks(range(len(by_day)))
ax3.set_xticklabels(by_day['date'], rotation=45, ha='right',
                    fontsize=8, color=TEXT)
ax3.tick_params(colors=TEXT)
for spine in ax3.spines.values():
    spine.set_visible(False)

# Main title
fig.suptitle('My Spotify Listening Trends', color=TEXT,
             fontsize=20, fontweight='bold', y=0.98)

# Subtitle
fig.text(0.5, 0.94,
         'Last 50 plays · Generated with Python + Spotify API',
         ha='center', fontsize=10, color='#888888', style='italic')

# Watermark
fig.text(0.99, 0.01, 'Built by Habib Olajire',
         ha='right', va='bottom',
         fontsize=9, color='#555555', style='italic')

# Spacing
plt.subplots_adjust(top=0.92, bottom=0.08,
                    left=0.08, right=0.96,
                    hspace=0.45, wspace=0.35)

# Save
plt.savefig('spotify_dashboard.png', dpi=150,
            bbox_inches='tight', facecolor='#0d0d0d')
plt.show()
print("Dashboard saved!")