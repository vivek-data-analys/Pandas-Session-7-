import pandas as pd 
import numpy as np 

np.random.seed(42)

member_id = np.arange(1,121)

plan = np.random.choice(["Silver","Gold","Platinum"],size=120)

Monthly_fee_inr = np.where(
    plan == "Silver",800,
    np.where(plan == "Gold",1200,1800)
)

months_paid = np.random.randint(1,12,size=120)

Age = np.random.randint(18,60,size=120)

trainer_sessions = np.random.randint(0,20,size=120)





gym_members = pd.DataFrame({
    "member_id" : member_id,
    "plan" : plan , 
    "Monthly_fee_inr":Monthly_fee_inr,
    "months_paid":months_paid,
    "Age":Age,
    "trainer_sessions": trainer_sessions
})

print(gym_members)

gym_members.to_csv("gym_members_raw.csv",index=False)
