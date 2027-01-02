
"""

HackerRank: Find the Runner-Up Score!
https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem?isFullScreen=true

Q.
Given the participants' score sheet for your University Sports Day, you are
required to find the runner-up score. You are given n scores. Store them in a
list and find the score of the runner-up.

""" 


n = int(input())

#converting into list of integer and removing space also
A = list(map(int, input().split()))

#shorting and converting back to list
sorted = sorted(set(A))

#printing second last element
print(sorted[-2])
