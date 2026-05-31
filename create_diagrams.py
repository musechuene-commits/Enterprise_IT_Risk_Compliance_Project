import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# Save diagrams inside the same project folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "diagrams")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def draw_vertical_flow(title, steps, filename):
    fig, ax = plt.subplots(figsize=(8, 10))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, len(steps) * 2 + 1)
    ax.axis("off")

    ax.text(
        5,
        len(steps) * 2 + 0.5,
        title,
        ha="center",
        va="center",
        fontsize=18,
        fontweight="bold"
    )

    y = len(steps) * 2 - 1

    for i, step in enumerate(steps):
        box = FancyBboxPatch(
            (2.5, y - 0.5),
            5,
            1,
            boxstyle="round,pad=0.15",
            linewidth=1.5,
            edgecolor="black",
            facecolor="white"
        )
        ax.add_patch(box)

        ax.text(5, y, step, ha="center", va="center", fontsize=12)

        if i < len(steps) - 1:
            arrow = FancyArrowPatch(
                (5, y - 0.55),
                (5, y - 1.45),
                arrowstyle="->",
                mutation_scale=15,
                linewidth=1.5,
                color="black"
            )
            ax.add_patch(arrow)

        y -= 2

    output_path = os.path.join(OUTPUT_DIR, filename)
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()


def draw_governance_framework():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis("off")

    ax.text(
        6,
        7.5,
        "IT Governance Framework",
        ha="center",
        fontsize=18,
        fontweight="bold"
    )

    boxes = {
        "Board / Executive Management": (3.5, 6.3, 5, 0.8),
        "IT Governance": (4.25, 5.0, 3.5, 0.8),
        "IT Risk Management": (0.8, 3.3, 2.4, 0.8),
        "Compliance Monitoring": (3.4, 3.3, 2.4, 0.8),
        "Security Controls": (6.0, 3.3, 2.4, 0.8),
        "Service Management (ITIL)": (8.6, 3.3, 2.6, 0.8),
        "Business Objectives": (4.0, 1.5, 4, 0.8),
    }

    for text, (x, y, w, h) in boxes.items():
        box = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.15",
            linewidth=1.5,
            edgecolor="black",
            facecolor="white"
        )
        ax.add_patch(box)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=11)

    def arrow(start, end):
        ax.add_patch(
            FancyArrowPatch(
                start,
                end,
                arrowstyle="->",
                mutation_scale=15,
                linewidth=1.5,
                color="black"
            )
        )

    arrow((6, 6.3), (6, 5.8))
    arrow((6, 5.0), (2.0, 4.1))
    arrow((6, 5.0), (4.6, 4.1))
    arrow((6, 5.0), (7.2, 4.1))
    arrow((6, 5.0), (9.9, 4.1))

    arrow((2.0, 3.3), (6, 2.3))
    arrow((4.6, 3.3), (6, 2.3))
    arrow((7.2, 3.3), (6, 2.3))
    arrow((9.9, 3.3), (6, 2.3))

    output_path = os.path.join(OUTPUT_DIR, "governance-framework.png")
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()


risk_steps = [
    "Identify Risk",
    "Assess Risk",
    "Determine Impact & Likelihood",
    "Assign Risk Rating",
    "Develop Mitigation Plan",
    "Assign Risk Owner",
    "Monitor & Review"
]

incident_steps = [
    "Incident Reported",
    "Log Incident",
    "Categorise Incident",
    "Investigate Root Cause",
    "Resolve Incident",
    "User Verification",
    "Close Ticket"
]

draw_vertical_flow("Risk Management Process", risk_steps, "risk-management-process.png")
draw_vertical_flow("Incident Management Process", incident_steps, "incident-management-process.png")
draw_governance_framework()

print("Diagrams created successfully.")
print(f"Files saved to: {OUTPUT_DIR}")