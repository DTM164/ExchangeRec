import csv
import json
from collections import defaultdict

# Read CSV with proper quote handling
with open('Linkedin Posts Competitor Analysis - Sheet1.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Basic stats by company
companies = defaultdict(lambda: {"count": 0, "total_likes": 0, "total_comments": 0, "total_engagement": 0, "posts": []})

for row in data:
    company = row.get('Company', '').strip()
    if not company or company in ['', 'Company']:
        continue
    
    try:
        likes = int(row.get('Likes', 0) or 0)
        comments = int(row.get('Comments', 0) or 0)
        engagement = int(row.get('Total Engagement', 0) or 0)
    except:
        likes = comments = engagement = 0
    
    companies[company]["count"] += 1
    companies[company]["total_likes"] += likes
    companies[company]["total_comments"] += comments
    companies[company]["total_engagement"] += engagement
    companies[company]["posts"].append({
        "text": row.get('Post Text', '')[:200],  # First 200 chars
        "likes": likes,
        "comments": comments,
        "engagement": engagement,
        "date": row.get('Date Posted', ''),
        "url": row.get('Post URL', '')
    })

# Print summary
print("=" * 80)
print("COMPETITOR ANALYSIS SUMMARY")
print("=" * 80)

for company in sorted(companies.keys()):
    stats = companies[company]
    if stats["count"] == 0:
        continue
    
    avg_likes = stats["total_likes"] / stats["count"]
    avg_comments = stats["total_comments"] / stats["count"]
    avg_engagement = stats["total_engagement"] / stats["count"]
    
    print(f"\n{company}:")
    print(f"  Total Posts: {stats['count']}")
    print(f"  Avg Likes: {avg_likes:.1f}")
    print(f"  Avg Comments: {avg_comments:.1f}")
    print(f"  Avg Total Engagement: {avg_engagement:.1f}")
    
    # Top 3 posts by engagement
    top_posts = sorted(stats["posts"], key=lambda x: x["engagement"], reverse=True)[:3]
    print(f"\n  Top 3 Posts by Engagement:")
    for i, post in enumerate(top_posts, 1):
        print(f"    {i}. Engagement: {post['engagement']} | Likes: {post['likes']} | Comments: {post['comments']}")
        print(f"       Preview: {post['text'][:150]}...")
        print()

print("\n" + "=" * 80)
