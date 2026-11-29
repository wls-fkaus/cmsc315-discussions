# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

Implementation:
Bubble Sort function creates a copy of the original order list so the original data stays unchanged. It compared adjacent order numbers and swaps them when in the wrong order which will continuously go on until the list is sorted.

The Merge Sort function uses recursion to divide the order list into smaller parts that are evenly split and sort them seperately. After tht the results will get combined and this continues until the entire list is sorted.

The Merge Function will do the Merge Sort and then appends any remaining order numbers to the result. In the main I displayed the original lists and then sort using both sort functions and then display both. 
For my edge cases I made a empty list and tried to sort it and also made a list with duplicate order numbers in the list as well to test.