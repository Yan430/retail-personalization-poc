import os
# 1. FIX: Add dummy credentials before any AWS imports
os.environ["AWS_ACCESS_KEY_ID"] = "fakeMyKeyId"
os.environ["AWS_SECRET_ACCESS_KEY"] = "fakeSecretAccessKey"
os.environ["AWS_DEFAULT_REGION"] = "us-west-2"

import streamlit as st
from pynamodb.models import Model
from pynamodb.attributes import UnicodeAttribute, ListAttribute

# 2. Define the Model
class UserProfile(Model):
    class Meta:
        table_name = "PersonalizationPOC"
        # 3. FIX: Change 'db' to 'localhost' 
        host = "https://glorious-palm-tree-xr59r76r95rf9qw-8000.app.github.dev"
        region = "us-west-2"

    user_id = UnicodeAttribute(hash_key=True)
    interests = ListAttribute(default=list)
    loyalty_tier = UnicodeAttribute(default="Bronze")

# 4. Initialize Table
if not UserProfile.exists():
    UserProfile.create_table(read_capacity_units=1, write_capacity_units=1, wait=True)

# 3. Streamlit UI
st.set_page_config(page_title="Personalization Lab", layout="centered")
st.title("🛒 Retail Personalization POC")
st.subheader("Alo Yoga Demo: DynamoDB + Python")

with st.form("user_form"):
    uid = st.text_input("User ID", value="yan_tst")
    tier = st.selectbox("Loyalty Tier", ["Bronze", "Silver", "Gold", "Platinum"])
    tags = st.text_input("Interests (comma separated)", value="yoga, kettlebells, bass")
    submit = st.form_submit_button("Update Profile")

if submit:
    # Save to DynamoDB
    interest_list = [tag.strip() for tag in tags.split(",")]
    user = UserProfile(user_id=uid, loyalty_tier=tier, interests=interest_list)
    user.save()
    st.success(f"Profile for {uid} updated in DynamoDB!")

# 4. Read/Display Section
st.divider()
st.write("### Current Database State (Live Lookup)")
if st.button("Refresh List"):
    users = UserProfile.scan()
    for u in users:
        st.json({"ID": u.user_id, "Tier": u.loyalty_tier, "Interests": u.interests})
