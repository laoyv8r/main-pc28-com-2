import json
import os


def load_site_data():
    """Return a list of site summary entries."""
    return [
        {
            "title": "加拿大28介绍页",
            "url": "https://main-pc28.com",
            "keywords": ["加拿大28", "PC28", "预测"],
            "tags": ["游戏", "开奖", "资料"],
            "description": "加拿大28综合信息平台，提供开奖数据与趋势参考。"
        },
        {
            "title": "加拿大28玩法指南",
            "url": "https://main-pc28.com/guide",
            "keywords": ["加拿大28", "玩法", "规则"],
            "tags": ["教学", "新手", "规则"],
            "description": "详细介绍加拿大28的玩法、投注方式及常见术语。"
        },
        {
            "title": "加拿大28历史开奖",
            "url": "https://main-pc28.com/history",
            "keywords": ["加拿大28", "历史", "开奖记录"],
            "tags": ["数据", "统计", "走势"],
            "description": "查看加拿大28历史开奖号码及走势图表。"
        },
        {
            "title": "加拿大28技巧分享",
            "url": "https://main-pc28.com/tips",
            "keywords": ["加拿大28", "技巧", "策略"],
            "tags": ["心得", "经验", "进阶"],
            "description": "资深玩家分享加拿大28实用技巧与资金管理方法。"
        }
    ]


def build_summary(entries):
    """Convert site entries into a structured summary string."""
    lines = []
    lines.append("=" * 56)
    lines.append("  站点资料结构化摘要")
    lines.append("=" * 56)
    lines.append("")

    for idx, entry in enumerate(entries, 1):
        lines.append(f"【条目 {idx}】")
        lines.append(f"  标题      : {entry['title']}")
        lines.append(f"  URL       : {entry['url']}")
        lines.append(f"  关键词    : {', '.join(entry['keywords'])}")
        lines.append(f"  标签      : {', '.join(entry['tags'])}")
        lines.append(f"  说明      : {entry['description']}")
        lines.append("")

    lines.append("-" * 56)
    lines.append(f"共收录 {len(entries)} 个站点资料条目")
    lines.append("=" * 56)
    return "\n".join(lines)


def generate_summary_file(filepath, data):
    """Write the summary text to a file."""
    summary = build_summary(data)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f"摘要已写入: {filepath}")


def print_summary(data):
    """Print the summary to console."""
    summary = build_summary(data)
    print(summary)


def main():
    site_data = load_site_data()
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "site_summary.txt")

    print_summary(site_data)
    generate_summary_file(output_path, site_data)


if __name__ == "__main__":
    main()