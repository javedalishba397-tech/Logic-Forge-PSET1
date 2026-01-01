contributions=[1,2,3,4,5]
def contribution_multiplier(contributions):
    n=len(contributions)
    impact=[1]*n
    for i in range(1,n):
        impact[i]=impact[i-1]*contributions[i-1]

    right_product=1
    for i in range(n-1,-1,-1):
        impact[i]*=right_product
        right_product*=contributions[i]
    return impact

print(contribution_multiplier(contributions))