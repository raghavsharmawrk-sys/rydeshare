# -*- coding: utf-8 -*-
"""
Created on Wed Nov 19 14:24:46 2025

@author: LENEVO X250
"""

import streamlit as st
from PIL import Image

st.set_page_config(page_title="RydeFair", page_icon="🚖", layout="wide")

def img_or_placeholder(filename, caption):
    try:
        st.image(f"images/{filename}", caption=caption, use_column_width=True)
    except:
        st.image("https://via.placeholder.com/800x400.png?text=" + caption.replace(" ","+"), caption=caption, use_column_width=True)

st.title("🚖 RydeFair")
st.subheader("A Smarter, Fairer Way to Ride & Share")

menu = [
    "Home", 
    "Book Ride & Negotiate Fare", 
    "Invite Friends & Share Fare", 
    "Fare Calculation", 
    "Driver Summary"
]
choice = st.sidebar.radio("Go to", menu, index=0)

# Home
if choice == "Home":
    img_or_placeholder("home_screen.png", "RydeFair Home - Search, Account, Recent Destinations")
    st.markdown(
        """
        Welcome to RydeFair!  
        🚕 Modern design inspired by Uber—but focused on fairness for all.
        - Search for rides
        - See recent & recommended destinations
        - Access account and notifications
        """
    )

# Book Ride & Negotiate Fare
elif choice == "Book Ride & Negotiate Fare":
    img_or_placeholder("negotiation.png", "Negotiate Fare - Chat with Driver")
    st.markdown(
        "### Negotiate Your Fare\nEnter your destination and offer your price. The driver can accept or counteroffer, and you negotiate live!"
    )
    destination = st.text_input("Destination", "")
    offered_fare = st.number_input("Your Proposed Fare (€)", min_value=1, max_value=200, value=15)
    if st.button("Send Offer"):
        st.success(f"Offer of €{offered_fare} sent to driver.")

    if st.button("Driver Counteroffers"):
        counter_fare = st.number_input("Driver's Counteroffer (€)", min_value=1, max_value=200, value=offered_fare+2)
        if st.button("Accept Counteroffer"):
            st.success(f"You and driver agreed on €{counter_fare}. Ride confirmed!")

# Invite Friends & Share Fare
elif choice == "Invite Friends & Share Fare":
    img_or_placeholder("invite_friends.png", "Invite Friends to Ride and Accept/Decline Invites")
    st.write("Invite your friends to join your ride. Each will receive a notification to accept or decline.")

    friends = st.text_area("Enter friends' names (comma separated):", "")
    invited = friends.split(",") if friends else []
    if st.button("Send Invites"):
        st.success(f"Invites sent to: {', '.join([f.strip() for f in invited if f.strip()])}")

    st.write("Accepted Invites (Demo):")
    accepted = st.multiselect("Who accepted?", options=[f.strip() for f in invited if f.strip()])
    if accepted:
        st.success("These friends have joined your ride: " + ", ".join(accepted))

# Fare Calculation
elif choice == "Fare Calculation":
    img_or_placeholder("fare_split.png", "Cab Fare Split - Dropoff Map & Individual Fares")
    st.markdown("### Dynamic Fare Split Calculator")
    st.write("Automatically splits the fare by kilometers traveled for each passenger.")
    num_passengers = st.slider("Number of Passengers", min_value=1, max_value=4, value=2)
    distances = []
    base_fare = st.number_input("Total Agreed Fare (€)", min_value=1, max_value=200, value=40)
    for i in range(num_passengers):
        km = st.number_input(f"Distance for Passenger {i+1} (km)", min_value=1, max_value=50, value=5)
        distances.append(km)
    if st.button("Calculate Fare Split"):
        total_km = sum(distances)
        fares = [round(base_fare * km/total_km,2) for km in distances]
        for idx, fare in enumerate(fares, 1):
            st.info(f"Passenger {idx} pays: €{fare}")

# Driver Summary
elif choice == "Driver Summary":
    img_or_placeholder("driver_summary.png", "Driver Payment & Ratings Summary")
    st.markdown("### Trip & Earnings Summary for Drivers")
    st.write("Total fare received, customer ratings and feedback.")
    total_received = st.number_input("Total Fare Received (€)", min_value=1, max_value=1000, value=80)
    st.write(f"Received: €{total_received}")
    rating = st.slider("Rate Your Experience", min_value=1.0, max_value=5.0, value=4.6)
    feedback = st.text_area("Customer Feedback")
    if st.button("Submit Summary"):
        st.success("Summary submitted! Thank you for driving fair.")

st.markdown("---")
st.caption("UI inspired by Uber | Prototype by RydeFair | Built with Streamlit")
