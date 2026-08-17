
print("---- Welcome to PayUp! ----")
event = input("event? ").strip()
cost = float(input("what was the cost? (in $)"))
service_charge = float( input("service charge? Enter a percentage (e.g 20): ") )
group_size = int(input("how many people were in your group? "))

service_charge_total = cost*service_charge/100
grand_total = cost+service_charge_total
total_per_person = grand_total/group_size

print()
print(f" ---- PayUp Breakdown ---- ")
print(f"Event:             {event}")
print(f"Cost:              ${cost:.2f}")
print(f"Service charge:    ${service_charge_total:.2f}")
print(f"Group size:        {group_size}")
print("--------------------------------")
print(f"Grand total:       ${grand_total:.2f}")
print(f"Each person pays:  ${total_per_person:.2f}")