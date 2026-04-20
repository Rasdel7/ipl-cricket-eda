import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os
warnings.filterwarnings('ignore')
os.chdir(os.path.dirname(os.path.abspath(__file__)))


df = pd.read_csv('matches.csv')
print("Dataset loaded! Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nSample data:")
print(df.head())

wins = df['winner'].value_counts().head(10)
print("\nMost wins by team:")
print(wins)

plt.figure(figsize=(12, 6))
colors = sns.color_palette('YlOrRd', len(wins))[::-1]
bars = plt.bar(wins.index, wins.values, color=colors, edgecolor='black')
for bar, val in zip(bars, wins.values):
    plt.text(bar.get_x() + bar.get_width()/2,
             bar.get_height() + 0.5,
             str(val), ha='center', fontsize=10, fontweight='bold')
plt.title('Most IPL Wins by Team (All Seasons)', fontsize=15)
plt.xlabel('Team')
plt.ylabel('Number of Wins')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('most_wins.png')
print("Most wins chart saved!")


plt.figure(figsize=(8, 5))
toss = df['toss_decision'].value_counts()
colors = ['#3498db', '#e74c3c']
plt.pie(toss.values, labels=toss.index, autopct='%1.1f%%',
        colors=colors, startangle=90,
        wedgeprops={'edgecolor': 'black'})
plt.title('Toss Decision - Bat vs Field', fontsize=14)
plt.tight_layout()
plt.savefig('toss_decision.png')
print("Toss decision chart saved!")


df['toss_match_win'] = df['toss_winner'] == df['winner']
toss_win_pct = df['toss_match_win'].value_counts(normalize=True) * 100
print(f"\nWon toss AND match: {toss_win_pct[True]:.1f}%")

plt.figure(figsize=(7, 5))
labels = ['Won Both', 'Won Toss Only']
values = [toss_win_pct[True], toss_win_pct[False]]
bars = plt.bar(labels, values, color=['#2ecc71', '#e74c3c'], edgecolor='black')
for bar, val in zip(bars, values):
    plt.text(bar.get_x() + bar.get_width()/2,
             bar.get_height() + 0.5,
             f'{val:.1f}%', ha='center', fontsize=12, fontweight='bold')
plt.title('Does Winning the Toss Help Win the Match?', fontsize=13)
plt.ylabel('Percentage (%)')
plt.ylim(0, 70)
plt.tight_layout()
plt.savefig('toss_vs_win.png')
print("Toss vs win chart saved!")


potm = df['player_of_match'].value_counts().head(10)
print("\nTop 10 Player of the Match awards:")
print(potm)

plt.figure(figsize=(10, 6))
colors = sns.color_palette('Blues_r', len(potm))
bars = plt.barh(potm.index, potm.values, color=colors, edgecolor='black')
for bar, val in zip(bars, potm.values):
    plt.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
             str(val), va='center', fontsize=10, fontweight='bold')
plt.title('Top 10 Player of the Match Awards', fontsize=14)
plt.xlabel('Number of Awards')
plt.tight_layout()
plt.savefig('player_of_match.png')
print("Player of match chart saved!")


plt.figure(figsize=(12, 5))
seasons = df['season'].value_counts().sort_index()
plt.plot(seasons.index, seasons.values,
         marker='o', color='#9b59b6', linewidth=2, markersize=8)
for x, y in zip(seasons.index, seasons.values):
    plt.text(x, y + 0.5, str(y), ha='center', fontsize=9)
plt.title('Number of IPL Matches Per Season', fontsize=14)
plt.xlabel('Season')
plt.ylabel('Number of Matches')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('matches_per_season.png')
print("Matches per season chart saved!")


win_type = df['result'].value_counts()
plt.figure(figsize=(7, 5))
plt.pie(win_type.values, labels=win_type.index,
        autopct='%1.1f%%', colors=['#f39c12', '#1abc9c', '#3498db'],
        startangle=90, wedgeprops={'edgecolor': 'black'})
plt.title('How Are IPL Matches Won?', fontsize=14)
plt.tight_layout()
plt.savefig('win_type.png')
print("Win type chart saved!")

print("\nEDA Complete! 6 charts saved.")
print("\nKey Insights:")
print(f"  Most successful team : {wins.index[0]} ({wins.values[0]} wins)")
print(f"  Top Player of Match  : {potm.index[0]} ({potm.values[0]} awards)")
print(f"  Winning toss helps   : {toss_win_pct[True]:.1f}% of the time")