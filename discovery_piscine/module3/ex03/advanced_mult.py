#!/usr/bin/env python3

table = 0

while table <= 10:
    multiplier = 0
    results = ""

    while multiplier <= 10:
        if multiplier > 0:
            results += " "
        results += str(table * multiplier)
        multiplier += 1

    print("Table of " + str(table) + ": " + results)
    table += 1
