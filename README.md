# Advent of Code 2024 - Python Solutions

This repository contains Python solutions for the first 10 days of Advent of Code 2024.

## Day 1: Historian Hysteria

This challenge involves processing two lists of location IDs. Part one requires sorting both lists and calculating the total distance by summing the absolute differences of paired elements. Part two introduces a different calculation, where the total distance is the sum of each number in the first list multiplied by its frequency in the second list.

## Day 2: Red-Nosed Reports

This puzzle focuses on validating reactor reports, which are sequences of numerical levels. A report is considered safe if its levels are either strictly increasing or decreasing, with adjacent levels differing by at most three. The second part of the challenge introduces a dampener, allowing the removal of a single level to make an unsafe report safe.

## Day 3: Mull It Over

In this challenge, you need to parse a corrupted memory string to find and execute multiplication instructions. The task is to identify valid `mul(X,Y)` patterns and sum their results. The second part introduces state-based execution, where `do()` and `don't()` commands control whether the multiplication operations are performed.

## Day 4: Ceres Search

This is a word search puzzle where you need to find all occurrences of the word "XMAS" in a grid of letters. The word can appear horizontally, vertically, diagonally, and in reverse. Part two of the challenge involves finding a specific pattern of 'A's surrounded by 'M' and 'S' in a diamond shape.

## Day 5: Print Queue

This problem is about validating the order of pages in a print queue based on a given set of ordering rules. You are given a list of updates, each a sequence of page numbers, and must check if they comply with the rules. For the first part, you sum the middle page number of all correctly ordered updates, and for the second part, you do the same for the incorrectly ordered ones after sorting them.

## Day 6: Guard Gallivant

This challenge requires simulating the movement of a guard on a 2D grid with obstacles. The guard follows a simple protocol: move forward if the path is clear, otherwise turn right. The first part asks for the number of distinct positions visited, while the second part asks how many single obstacle placements would cause the guard to enter a loop.

## Day 7: Bridge Repair

This puzzle involves determining if a target number can be achieved by inserting `+` and `*` operators between a given list of numbers, with left-to-right evaluation. The first part asks for the sum of target values for all solvable equations. The second part introduces a new operator, concatenation, and asks for the same sum.

## Day 8: Resonant Collinearity

This challenge is about finding "antinodes" on a grid of antennas, each with a specific frequency. An antinode is a point on the line connecting two antennas of the same frequency, where one is twice as far as the other. The first part is to count all unique antinode locations, and the second part introduces a different condition for antinodes.

## Day 9: Disk Fragmenter

This problem simulates a disk defragmentation process based on a compact disk map. You need to expand the map into a full disk representation and then compact it by moving file blocks to the leftmost available space. The first part asks for a checksum of the compacted disk, while the second part introduces a different defragmentation strategy.

## Day 10: Hoof It

This challenge involves finding and scoring hiking trails on a topographic map. A trail is a path from a height of 0 to 9 with steps of increasing height by 1. The first part requires calculating the sum of scores for all trailheads, and the second part introduces a different scoring system called "rating".
