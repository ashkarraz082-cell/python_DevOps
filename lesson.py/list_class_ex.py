cities=["london", "lod", "rome", "barcelona"]
longest_city = max(cities, key=len)
print (f"{longest_city} is the longest city name")

nums=[23, 56, -22, -55, 511 ]
res_negative = 0
res_positive = 0
for num in nums:
    if num < 0:
        res_negative += num
        print(f"{num} is negative, summing: {res_negative}")
    elif num > 0:
        res_positive += num
        print(f"{num} is positive, summing: {res_positive}")

nums_2=[12,45,76,0,9,87,422]
res_before = 1
res_after = 1
for num in nums_2:
    if num ==0:
        print(f"{num} is zero, stopping the loop")
        break
    res_before *= num
    print(f"multiplying before the zero: {res_before}")
for num in nums_2[nums_2.index(0)+1:]:
    res_after *= num
    print(f"multiplying after the zero: {res_after}")
