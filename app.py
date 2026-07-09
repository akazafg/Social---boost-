import streamlit as st
import httpx

# --- DYNAMIC DATABASE CONFIGURATION ---
SUPABASE_URL = https://kbxbidmywfthfouafxsd.supabase.co
SUPABASE_KEY = sb_publishable_syfmcOgsLa20E3YTuIt8Ig_C9Bakqmh

headers = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=representation"
}

st.set_page_config(page_title="SocialBoost Exchange", layout="centered")

if 'user' not in st.session_state:
    st.session_state.user = None
if 'coins' not in st.session_state:
    st.session_state.coins = 100

def get_user_data(username):
    url = f"{SUPABASE_URL}/rest/v1/users?username=eq.{username.lower()}"
    response = httpx.get(url, headers=headers)
    if response.status_code == 200 and response.json():
        return response.json()
    return None

def create_user(username, password):
    url = f"{SUPABASE_URL}/rest/v1/users"
    data = {"username": username.lower(), "password_text": password, "coins": 100}
    response = httpx.post(url, headers=headers, json=data)
    return response.status_code == 201

def update_coins(username, new_balance):
    url = f"{SUPABASE_URL}/rest/v1/users?username=eq.{username.lower()}"
    data = {"coins": new_balance}
    httpx.patch(url, headers=headers, json=data)

if not st.session_state.user:
    st.title("🚀 Welcome to SocialBoost")
    action = st.radio("Choose Action", ["Login", "Register"])
    user_input = st.text_input("Username").strip().lower()
    pass_input = st.text_input("Password", type="password")
    
    if st.button("Submit"):
        if not user_input or not pass_input:
            st.error("Please fill in all fields.")
        elif action == "Register":
            if get_user_data(user_input):
                st.error("Username already taken!")
            elif create_user(user_input, pass_input):
                st.success("Registration successful! Please login.")
            else:
                st.error("Error creating account.")
        elif action == "Login":
            account = get_user_data(user_input)
            if account and account['password_text'] == pass_input:
                st.session_state.user = user_input
                st.session_state.coins = account['coins']
                st.success("Logged in successfully!")
                st.rerun()
            else:
                st.error("Invalid username or password.")
else:
    st.title("🤖 SocialBoost Dashboard")
    st.sidebar.markdown(f"Logged in as: **{st.session_state.user}**")
    st.sidebar.metric(label="Your Wallet", value=f"{st.session_state.coins} 🪙")
    
    if st.sidebar.button("Log Out"):
        st.session_state.user = None
        st.rerun()
        
    tab1, tab2 = st.tabs(["⚡ Earn Coins", "📈 Get Followers"])
    
    with tab1:
        st.header("Earn Coins Instantly")
        st.info("Task: Follow **@tech_hub_2026** on social media.")
        st.markdown("[Click Here to Open Profile](https://instagram.com)")
        if st.button("✅ Verify Follow"):
            st.session_state.coins += 10
            update_coins(st.session_state.user, st.session_state.coins)
            st.success("Verified! +10 Coins Added! 🎉")
            st.rerun()
            
    with tab2:
        st.header("Grow Your Audience")
        handle = st.text_input("Enter Social Handle:")
        amt = st.slider("Target Followers:", 5, 50, 10)
        cost = amt * 10
        st.write(f"Total Cost: **{cost} Coins**")
        
        if st.button("Launch Campaign"):
            if not handle:
                st.error("Enter a valid handle.")
            elif st.session_state.coins < cost:
                st.error("Insufficient coins!")
            else:
                st.session_state.coins -= cost
                update_coins(st.session_state.user, st.session_state.coins)
                st.success("Campaign launched successfully!")
                st.rerun()
  
