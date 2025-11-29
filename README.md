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

## Day 11: Plutonian Pebbles

This challenge involves simulating the evolution of a line of numbered stones. The stones change based on a set of rules: a stone with the number 0 becomes 1, a stone with an even number of digits splits into two, and any other stone's number is multiplied by 2024. The task is to calculate the total number of stones after 25 and 75 blinks.

## Day 12: Garden Groups

This puzzle is about analyzing a grid of garden plots, each with a specific plant. You need to identify contiguous regions of the same plant, and for each region, calculate its area and perimeter. The first part asks for the sum of the products of area and perimeter for all regions, and the second part introduces a new metric called "sides".

## Day 13: Claw Contraption

This challenge involves a set of claw machines, each with two arms and a prize. You need to determine if the prize can be reached by a linear combination of the two arms. The first part asks for the sum of scores for all reachable prizes, and the second part introduces a large offset to the prize coordinates.

## Day 14: Restroom Redoubt

This puzzle simulates the movement of robots in a rectangular area. Each robot has a starting position and a velocity, and moves in a wrapping grid. The first part asks for the product of the number of robots in each quadrant after 100 steps, and the second part asks for the first time step where all robots are in unique positions.

## Day 15: Warehouse Woes

This challenge is a sokoban-like puzzle where you control a robot in a warehouse with boxes. The robot can push boxes, but only if there is empty space behind them. The task is to follow a sequence of moves and calculate the sum of 100 * row + col for each box's final position.

## Day 16: Reindeer Maze

This puzzle is a shortest path problem on a grid with a twist. You need to find the shortest path from a starting point 'S' to an ending point 'E', but turning costs a significant amount of time. The first part asks for the minimum time to reach the end, and the second part is a placeholder.

## Day 17: Chronospatial Computer

This challenge involves a custom computer with a simple instruction set. You are given initial values for three registers and a program, and you need to simulate the program's execution and find the output. The second part asks you to find an initial value for one of the registers that makes the program output its own source code.

## Day 18: RAM Run

This puzzle is a pathfinding problem on a grid with a large number of obstacles. You need to find the shortest path from the top-left to the bottom-right corner of a grid, avoiding the obstacles. The second part asks you to find the first obstacle that makes the path impossible.

## Day 19: Linen Layout

This challenge is a string parsing problem where you are given a set of towels and a list of patterns. You need to determine if a pattern can be formed by concatenating the towels. The first part asks for the number of valid patterns, and the second part asks for the total number of ways to form all patterns.

## Day 20: Race Condition

This puzzle is another shortest path problem on a grid, but with a cheating mechanic. You need to find the shortest path from 'S' to 'E', but you can take a shortcut between any two non-obstacle cells. The first part asks for the number of shortcuts that reduce the travel time by at least 100, and the second part is a placeholder.

## Day 21: Keypad Conundrum

This challenge involves a custom keypad and a set of codes. You need to calculate the length of the path to type each code on the keypad, and then expand the path on a different keypad. The first part asks for the sum of the product of the numeric value of each code and its expanded length, and the second part asks for the same with a larger expansion depth.

## Day 22: Monkey Market

This puzzle is about a pseudo-random number generator. You are given a set of initial secrets, and for each secret, you need to generate a sequence of prices. The first part asks for the sum of the final secrets, and the second part asks for the maximum price of a specific sequence pattern.

## Day 23: LAN Party

This challenge is a graph problem where you are given a network of computers. You need to find all triangles in the graph and the largest clique. The first part asks for the number of triangles, and the second part asks for the nodes in the largest clique.

## Day 24: Crossed Wires

This puzzle is a digital logic simulation. You are given a set of initial values for some wires and a list of logic gates. You need to simulate the circuit until the values stabilize and then calculate a final value based on the output wires. The second part is a placeholder.

## Day 25: Code Chronicle

This challenge is a pattern matching problem where you are given a set of locks and keys, each represented by a 5x5 grid of '#' and '.'. You need to determine how many key-lock pairs can fit together. The first part asks for the total number of fitting pairs, and the second part is a placeholder.
