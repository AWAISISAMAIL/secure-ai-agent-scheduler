import asyncio
import time
import re


# ==========================================
# SECURITY VALIDATION
# ==========================================
def validate_agent_name(agent_name):
    """
    Allow only letters, numbers, underscores, and hyphens.
    Block potentially dangerous characters.
    """
    if not re.match(r"^[a-zA-Z0-9_-]+$", agent_name):
        return False
    return True


# ==========================================
# AI ENGINE TASK
# ==========================================
async def process_ai_data(agent_name):
    print(f"🧠 [AI ENGINE] Agent '{agent_name}' started processing data...")

    # Simulate heavy AI processing
    await asyncio.sleep(3)

    print(f"✅ [AI ENGINE] Agent '{agent_name}' finished processing!")
    return f"Processed Data for {agent_name}"


# ==========================================
# REPORT GENERATION TASK
# ==========================================
async def generate_report(agent_name, processed_data):
    print(f"📊 [REPORTER] Generating report for '{agent_name}'...")

    # Simulate report generation
    await asyncio.sleep(2)

    print(f"✅ [REPORTER] Report for '{agent_name}' is ready!")
    return f"Report_v1_{agent_name}.pdf"


# ==========================================
# REQUEST HANDLER
# ==========================================
async def handle_request(agent_name):
    print(f"\n📥 [NEW REQUEST] Client requested Agent: '{agent_name}'")

    # Security Check
    if not validate_agent_name(agent_name):
        print(f"🚨 [SECURITY ALERT] Malicious input blocked: '{agent_name}'")
        return "BLOCKED"

    start_time = time.time()

    # Start AI processing in the background
    ai_task = asyncio.create_task(
        process_ai_data(agent_name)
    )

    print("🔔 [NOTIFICATION] Client informed: Your task is in the pipeline!")

    # Wait for AI processing to finish
    processed_data = await ai_task

    # Generate report
    report_file = await generate_report(
        agent_name,
        processed_data
    )

    end_time = time.time()

    print(
        f"⏱️ [PERFORMANCE] Agent '{agent_name}' completed in "
        f"{end_time - start_time:.2f} seconds"
    )

    return report_file


# ==========================================
# MAIN FUNCTION
# ==========================================
async def main():
    print("🚀 Secure AI Agent Scheduler Starting...")

    requests = [
        handle_request("SaaS_Bot_2026"),
        handle_request("Hacker_Bot; rm -rf /")
    ]

    await asyncio.gather(*requests)


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================
asyncio.run(main())
