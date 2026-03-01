import streamlit as st
import os
import json
import uuid
from groq import Groq
from dotenv import load_dotenv

# --- 1. SETUP ---
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="Grand PyHotel", page_icon="🏨", layout="centered")

# --- 2. DATABASE ---
ROOMS = {
    "STANDARD": {"price": 150, "desc": "Cozy room with queen bed", "available": 5},
    "DELUXE": {"price": 250, "desc": "Spacious room with city view", "available": 2},
    "SUITE": {"price": 550, "desc": "Luxury suite with jacuzzi", "available": 1}
}

if "bookings" not in st.session_state:
    st.session_state.bookings = {}


# --- 3. TOOLS ---
def check_availability(room_type: str = None) -> str:
    if room_type:
        rt = room_type.upper()
        if rt in ROOMS:
            data = ROOMS[rt]
            return f"{rt} Room: ${data['price']}/night. Available: {data['available']} left."
        return "Error: Invalid room type. We have Standard, Deluxe, and Suite."
    return "We have Standard, Deluxe, and Suite rooms available."


def book_room(guest_name: str, room_type: str, nights: int) -> str:
    # --- CRITICAL SAFETY CHECKS ---
    if not guest_name or str(guest_name).lower() in ["user", "guest", "none"]:
        return "ERROR: I need the guest's real NAME to proceed."

    if not nights or int(nights) < 1:
        return "ERROR: I need the number of NIGHTS to proceed."

    rt = room_type.upper()
    if rt not in ROOMS:
        return "Error: Invalid room type."
    if ROOMS[rt]["available"] <= 0:
        return f"Sorry, the {rt} room is sold out."

    # Execute Booking
    booking_id = str(uuid.uuid4())[:8]
    total = ROOMS[rt]["price"] * int(nights)
    ROOMS[rt]["available"] -= 1

    st.session_state.bookings[booking_id] = {"name": guest_name, "room": rt, "nights": nights}
    return f"SUCCESS: Booked #{booking_id} for {guest_name}. {rt} Room, {nights} nights. Total: ${total}. Payment due at check-in."


TOOLS = {
    "check_availability": check_availability,
    "book_room": book_room
}

# --- 4. AI ENGINE ---
# We make the prompt VERY specific about missing information
SYSTEM_PROMPT = """
You are a Hotel Concierge Agent at the 'Grand PyHotel'.

### YOUR PROTOCOL:
1. **MISSING INFO:** If the user wants to book but you do NOT have their **Name**, **Room Type**, and **Number of Nights**, do NOT use the tool. Just ASK them for the missing details.
2. **HAVE INFO:** Only when you have ALL 3 details, output the JSON.

### TOOL FORMAT (JSON ONLY):
If you have all details, output ONLY this JSON structure. No text before or after.
{"tool": "book_room", "params": {"guest_name": "John Doe", "room_type": "Deluxe", "nights": 3}}

If no tool is needed, reply normally.
"""


def query_groq(messages):
    client = Groq(api_key=api_key)
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # CORRECT NEW MODEL
        messages=messages,
        temperature=0.1
    )
    return completion.choices[0].message.content


# --- 5. UI LOGIC ---
st.title("🏨 Grand PyHotel Concierge")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display History
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("How can I help you?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Process with AI
    with st.chat_message("assistant"):
        with st.spinner("Processing..."):

            # 1. Prepare Context
            groq_messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            groq_messages.extend(st.session_state.messages[-8:])

            try:
                # 2. Get AI Response
                response_text = query_groq(groq_messages)

                # 3. Check for Tool (JSON)
                if "{" in response_text and "tool" in response_text:

                    # Try to parse the JSON
                    try:
                        json_str = response_text[response_text.find("{"):response_text.rfind("}") + 1]
                        tool_data = json.loads(json_str)

                        tool_name = tool_data.get("tool")
                        tool_args = tool_data.get("params", {})

                        # Run the Tool
                        if tool_name in TOOLS:
                            result = TOOLS[tool_name](**tool_args)

                            # Feed result back to AI
                            groq_messages.append({"role": "assistant", "content": response_text})
                            groq_messages.append({
                                "role": "system",
                                "content": f"SYSTEM TOOL OUTPUT: {result}. Now tell the user the result politely."
                            })

                            final_response = query_groq(groq_messages)

                            st.markdown(final_response)
                            st.session_state.messages.append({"role": "assistant", "content": final_response})
                        else:
                            st.error(f"Tool {tool_name} not found.")

                    except Exception as e:
                        # Fallback if JSON fails
                        st.markdown(f"Error processing booking: {e}")

                else:
                    # No tool needed (e.g., asking for name), just print text
                    st.markdown(response_text)
                    st.session_state.messages.append({"role": "assistant", "content": response_text})

            except Exception as e:
                st.error(f"Connection Error: {e}")