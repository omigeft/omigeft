
import os
import json
import urllib.request
from datetime import datetime

README_PATH = "README.md"
TOKEN = os.environ.get("GH_TOKEN")

# Repositories grouped by contributor status
REPOSITORIES = {
    "first": [
        ("SwarmEQA", "omigeft/SwarmEQA"),
        ("Python Motion Planning", "ai-winter/python_motion_planning"),
        ("ROS Motion Planning Visualizer (RMPV)", "ai-winter/ros_motion_planning_visualizer"),
        ("QT Chatroom", "omigeft/QTChatroom"),
        ("Chinese Clinical Terminology Standardization Task",
         "omigeft/Chinese-Clinical-Terminology-Standardization-Task"),
        ("RVSC Medical Image Segmentation",
         "omigeft/RVSC-Medical-Image-Segmentation"),
        ("EterPlan", "omigeft/eterplan"),
        ("Network Sniffer", "omigeft/network-sniffer"),
    ],
    "other": [
        ("ROS Motion Planning", "ai-winter/ros_motion_planning"),
        ("AirVLN", "AirVLN/AirVLN"),
        ("AirGroundVLN", "peakpang/AirGroundVLN"),
    ],
}

def get_repo_info(repo):
    url = f"https://api.github.com/repos/{repo}"

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "README-Repository-Updater",
    }

    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    request = urllib.request.Request(url, headers=headers)

    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))

    return {
        "created": data["created_at"][:7],
        "updated": data["updated_at"][:7],
        "updated_raw": data["updated_at"],
        "stars": data["stargazers_count"],
    }


def generate_table(repositories):
    results = []

    for name, repo in repositories:
        print(f"Fetching {repo} ...")
        info = get_repo_info(repo)

        results.append({
            "name": name,
            "url": f"https://github.com/{repo}",
            **info,
        })

    # Sort by exact last update timestamp, newest first
    results.sort(
        key=lambda x: x["updated_raw"],
        reverse=True
    )

    lines = [
        "| Repository | Stars | Created Time | Last Updated |",
        "|---|---:|---|---|",
    ]

    for item in results:
        lines.append(
            f"| [{item['name']}]({item['url']}) "
            f"| ⭐ {item['stars']:,} "
            f"| {item['created']} "
            f"| {item['updated']} |"
        )

    return "\n".join(lines)


def replace_section(content, start_marker, end_marker, table):
    if start_marker not in content or end_marker not in content:
        raise ValueError(
            f"Missing markers: {start_marker} / {end_marker}"
        )

    start = content.index(start_marker) + len(start_marker)
    end = content.index(end_marker, start)

    return (
        content[:start]
        + "\n\n"
        + table
        + "\n\n"
        + content[end:]
    )


with open(README_PATH, "r", encoding="utf-8") as f:
    content = f.read()

content = replace_section(
    content,
    "<!-- FIRST_TABLE_START -->",
    "<!-- FIRST_TABLE_END -->",
    generate_table(REPOSITORIES["first"])
)

content = replace_section(
    content,
    "<!-- OTHER_TABLE_START -->",
    "<!-- OTHER_TABLE_END -->",
    generate_table(REPOSITORIES["other"])
)

with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("README updated successfully!")
