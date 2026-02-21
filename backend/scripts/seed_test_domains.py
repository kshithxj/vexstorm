"""
Seed Test Domains — Seed the database with test domains for development.
"""

TEST_DOMAINS = [
    {"domain": "stripe.com", "services": ["Cloud Infrastructure", "DevOps"]},
    {"domain": "notion.so", "services": ["AI/ML", "Product Development"]},
    {"domain": "vercel.com", "services": ["Cloud Migration", "DevOps"]},
    {"domain": "linear.app", "services": ["Product Development", "Consulting"]},
    {"domain": "figma.com", "services": ["AI/ML", "Cloud Infrastructure"]},
]


def main():
    """Print test domains for pipeline testing."""
    print("📋 Test Domains for Pipeline Testing:")
    print("-" * 50)
    for i, entry in enumerate(TEST_DOMAINS, 1):
        print(f"  {i}. {entry['domain']} → {', '.join(entry['services'])}")
    print("-" * 50)
    print(f"Total: {len(TEST_DOMAINS)} domains")


if __name__ == "__main__":
    main()
