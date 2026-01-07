import csv
import re
from collections import defaultdict

# Read CSV
with open('Linkedin Posts Competitor Analysis - Sheet1.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    data = [row for row in reader if row.get('Company', '').strip() and row.get('Company', '').strip() not in ['', 'Company']]

# Helper functions
def classify_post_type(text):
    """Classify post into archetypes"""
    text_lower = text.lower()
    
    if any(word in text_lower for word in ['we are pleased', 'proud to announce', 'thrilled to share', 'excited to announce', 'big news', 'introducing']):
        return 'Announcement'
    elif any(word in text_lower for word in ['join us', 'register', 'meet us', 'speaking at', 'panel', 'webinar', 'event']):
        return 'Event'
    elif any(word in text_lower for word in ['inflows', 'outflows', 'week', 'last week', 'this week', 'market', 'btc', 'eth']):
        return 'Market Pulse'
    elif any(word in text_lower for word in ['read', 'explore', 'dive', 'breakdown', 'guide', 'whitepaper', 'report']):
        return 'Educational/Thought Leadership'
    elif any(word in text_lower for word in ['thank you', 'great to', 'grateful', 'looking forward']):
        return 'Gratitude/Recap'
    else:
        return 'Other'

def extract_hook(text):
    """Extract first 1-2 lines as hook"""
    lines = text.split('\n')
    if len(lines) > 0:
        return lines[0].strip()[:150]
    return text[:150]

def has_data_points(text):
    """Check if post contains data/numbers"""
    return bool(re.search(r'[\d,\.]+[%$MBK]|US\$|billion|million', text))

def has_cta(text):
    """Check if post has a CTA"""
    text_lower = text.lower()
    return any(phrase in text_lower for phrase in ['read more', 'learn more', 'register', 'join us', 'explore', 'discover', 'download'])

def has_emoji(text):
    """Check if post uses emojis"""
    emoji_pattern = re.compile("[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF\U0001F1E0-\U0001F1FF\u2600-\u26FF\u2700-\u27BF]")
    return bool(emoji_pattern.search(text))

# Analyze posts by company
company_analysis = defaultdict(lambda: {
    "archetypes": defaultdict(int),
    "with_data": 0,
    "with_cta": 0,
    "with_emoji": 0,
    "total": 0,
    "high_engagement_posts": []
})

for row in data:
    company = row['Company'].strip()
    text = row.get('Post Text', '')
    
    try:
        engagement = int(row.get('Total Engagement', 0) or 0)
    except:
        engagement = 0
    
    archetype = classify_post_type(text)
    
    company_analysis[company]["total"] += 1
    company_analysis[company]["archetypes"][archetype] += 1
    if has_data_points(text):
        company_analysis[company]["with_data"] += 1
    if has_cta(text):
        company_analysis[company]["with_cta"] += 1
    if has_emoji(text):
        company_analysis[company]["with_emoji"] += 1
    
    if engagement > 50:  # High engagement threshold
        company_analysis[company]["high_engagement_posts"].append({
            "engagement": engagement,
            "archetype": archetype,
            "hook": extract_hook(text),
            "has_data": has_data_points(text),
            "has_cta": has_cta(text),
            "has_emoji": has_emoji(text),
            "text": text
        })

# Print analysis
print("=" * 100)
print("DEEP COMPETITIVE ANALYSIS: POST PATTERNS & FORMULAS")
print("=" * 100)

for company in ['Bitwise Asset Management', 'Bitwise Europe', 'CoinShares', 'XBTO']:
    stats = company_analysis[company]
    print(f"\n{'='*100}")
    print(f"{company.upper()}")
    print(f"{'='*100}")
    print(f"\nTotal Posts Analyzed: {stats['total']}")
    
    print(f"\n--- ARCHETYPE DISTRIBUTION ---")
    for archetype, count in sorted(stats["archetypes"].items(), key=lambda x: x[1], reverse=True):
        pct = (count / stats['total']) * 100
        print(f"  {archetype}: {count} ({pct:.1f}%)")
    
    print(f"\n--- CONTENT PATTERNS ---")
    print(f"  Posts with Data/Numbers: {stats['with_data']} ({stats['with_data']/stats['total']*100:.1f}%)")
    print(f"  Posts with CTA: {stats['with_cta']} ({stats['with_cta']/stats['total']*100:.1f}%)")
    print(f"  Posts with Emojis: {stats['with_emoji']} ({stats['with_emoji']/stats['total']*100:.1f}%)")
    
    # High engagement analysis
    high_eng = sorted(stats["high_engagement_posts"], key=lambda x: x["engagement"], reverse=True)[:5]
    print(f"\n--- TOP 5 HIGH-ENGAGEMENT POSTS ---")
    for i, post in enumerate(high_eng, 1):
        print(f"\n  #{i} | Engagement: {post['engagement']} | Type: {post['archetype']}")
        print(f"       Data: {'Yes' if post['has_data'] else 'No'} | CTA: {'Yes' if post['has_cta'] else 'No'} | Emoji: {'Yes' if post['has_emoji'] else 'No'}")
        print(f"       Hook: {post['hook']}")

print("\n" + "=" * 100)
print("END OF ANALYSIS")
print("=" * 100)
