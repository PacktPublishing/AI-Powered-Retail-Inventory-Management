on_hand, daily_demand, lead_time = 0, 12.64, 14
demand_during_lead_time = daily_demand * lead_time
stock_left_at_arrival = on_hand - demand_during_lead_time
print(f"Demand during lead time: {demand_during_lead_time}")
print(f"Stock left when reorder arrives (if ordered today, zero safety stock): {stock_left_at_arrival}")
