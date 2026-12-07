
import os
import json
import urllib.request

README_PATH = "README.md"
TOKEN = os.environ.get("GH_TOKEN")

# Repository information
# Description and Technologies are maintained here.
REPOSITORIES = {
    "first": [
        {
            "name": "SwarmEQA",
            "repo": "omigeft/SwarmEQA",
            "description": "Official Repository of SwarmEQA: Multi-UAV Embodied Question Answering",
            "tech": [
                "Python", "PyTorch"
            ],
        },
        {
            "name": "Python Motion Planning",
            "repo": "ai-winter/python_motion_planning",
            "description": "Motion planning and Navigation of AGV/AMR: Python implementation.",
            "tech": ["Python"],
        },
        {
            "name": "ROS Motion Planning Visualizer (RMPV)",
            "repo": "ai-winter/ros_motion_planning_visualizer",
            "description": "A Rviz Plugin used in path visualization and curve generation.",
            "tech": ["C++", "ROS", "Qt"],
        },
        {
            "name": "QT Chatroom",
            "repo": "omigeft/QTChatroom",
            "description": "A desktop chatroom software implemented using QT.",
            "tech": ["C++", "Qt"],
        },
        {
            "name": "Chinese Clinical Terminology Standardization Task",
            "repo": "omigeft/Chinese-Clinical-Terminology-Standardization-Task",
            "description": "Implementing CHIP2021-Task 3 based on LLM Ziya.",
            "tech": ["Python", "PyTorch"],
        },
        {
            "name": "RVSC Medical Image Segmentation",
            "repo": "omigeft/RVSC-Medical-Image-Segmentation",
            "description": "Multiple approaches for completing RVSC, including UNet with attention, UNet++ and U2Net.",
            "tech": ["Python", "PyTorch"],
        },
        {
            "name": "EterPlan",
            "repo": "omigeft/eterplan",
            "description": "A WeChat miniprogram using Ebbinghaus's forgetting curve intelligence to help users learn and memorize.",
            "tech": ["JavaScript", "WeChat"],
        },
        {
            "name": "Network Sniffer",
            "repo": "omigeft/network-sniffer",
            "description": "A simple network sniffer (packet capture and analysis) tool developed with PyQt5.",
            "tech": ["Python", "Qt"],
        },
    ],

    "other": [
        {
            "name": "ROS Motion Planning",
            "repo": "ai-winter/ros_motion_planning",
            "description": "Motion planning and Navigation of AGV/AMR: ROS planner plugin implementation.",
            "tech": ["C++", "ROS"],
        },
        {
            "name": "AirVLN",
            "repo": "AirVLN/AirVLN",
            "description": "AerialVLN: Vision-and-Language Navigation for UAVs.",
            "tech": ["Python", "PyTorch"],
        },
        {
            "name": "AirGroundVLN",
            "repo": "peakpang/AirGroundVLN",
            "description": "AirGroundVLN: A Large-Scale Benchmark for Goal-Oriented Air-Ground Collaborative Vision-and-Language Navigation.",
            "tech": ["Python", "PyTorch"],
        },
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

    # Use pushed_at instead of updated_at
    pushed_at = data.get("pushed_at")

    return {
        "created": data["created_at"][:7],
        "updated": pushed_at[:7] if pushed_at else "N/A",
        "updated_raw": pushed_at or "",
        "stars": data["stargazers_count"],
    }



# Technology badges
TECH_BADGES = {
    "Python": '<img src="https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=yellow"/>',
    "PyTorch": '<img src="https://img.shields.io/badge/-PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white"/>',
    "C++": '<img src="https://img.shields.io/badge/-C++-00599C?style=flat&logo=c%2B%2B"/>',
    "ROS": '<img src="https://img.shields.io/badge/-ROS-22314E?style=flat&logo=ros"/>',
    "Qt": '<img src="https://img.shields.io/badge/-Qt-41CD52?style=flat&logo=qt&logoColor=white"/>',
    "JavaScript": '<img src="https://img.shields.io/badge/-JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black"/>',
    "WeChat": '<img src="https://img.shields.io/badge/-WeChat-07C160?style=flat&logo=wechat&logoColor=white"/>',
}


def generate_table(repositories):
    results = []

    for item in repositories:
        repo = item["repo"]
        print(f"Fetching {repo} ...")

        info = get_repo_info(repo)

        results.append({
            **item,
            **info,
        })

    # Sort by exact updated_at timestamp, newest first
    results.sort(
        key=lambda x: x["updated_raw"],
        reverse=True
    )

    lines = [
        "| 📦 Repository | 📝 Description | 🛠️ Technologies | ⭐ Stars | 📅 Created | 🔄 Last Updated |",
        "|:---|:---|:---|---:|---:|---:|",
    ]

    for item in results:
        tech_html = " ".join(
            TECH_BADGES[tech]
            for tech in item["tech"]
        )

        line = (
            f"| [{item['name']}](https://github.com/{item['repo']}) "
            f"| {item['description']} "
            f"| {tech_html} "
            f"| {item['stars']:,} "
            f"| {item['created']} "
            f"| {item['updated']} |"
        )

        lines.append(line)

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

# Update first-contributor table
content = replace_section(
    content,
    "<!-- FIRST_TABLE_START -->",
    "<!-- FIRST_TABLE_END -->",
    generate_table(REPOSITORIES["first"])
)

# Update non-first-contributor table
content = replace_section(
    content,
    "<!-- OTHER_TABLE_START -->",
    "<!-- OTHER_TABLE_END -->",
    generate_table(REPOSITORIES["other"])
)

with open(README_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("README updated successfully!")
