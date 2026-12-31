import pandas as pd 

gym_members = pd.read_csv("gym_members_raw.csv")


gym_members["total_paid_inr"] =  (gym_members["Monthly_fee_inr"] *gym_members["months_paid"])

gym_members["gst_inr"] = (
    gym_members["total_paid_inr"] * 0.18
).round(2)

print(gym_members)

print(gym_members.head(5))

print("Total Collection:",gym_members["total_paid_inr"].sum())


gym_members["Age_group"] = gym_members["Age"].apply(lambda a: "Youth" if a < 25 else (
    "Adult" if a <= 40 else "Senior"
) )


gym_members.to_csv("gym_member_csv",index=False)











