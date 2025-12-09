package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

// Day 03, Part 1

// func main() {
// 	scanner := bufio.NewScanner(os.Stdin)

// 	sum := 0

// 	for scanner.Scan() {
// 		line := scanner.Text()
// 		s := strings.Split(line, "")

// 		var combos []int

// 		for i := 0; i < len(s); i++ {
// 			for j := i + 1; j < len(s); j++ {
// 				c := string(s[i]) + string(s[j])

// 				n, _ := strconv.Atoi(c)
// 				combos = append(combos, n)
// 			}
// 		}

// 		sort.Slice(combos, func(i, j int) bool {
// 			return combos[i] > combos[j] // reverse order
// 		})

// 		//
// 		sum += combos[0]
// 	}

// 	if err := scanner.Err(); err != nil {
// 		fmt.Fprintln(os.Stderr, "scan error:", err)
// 		os.Exit(1)
// 	}

//		fmt.Println(sum)
//	}

// Part 2: Doing the combinations takes too long
// https://www.geeksforgeeks.org/dsa/maximum-k-digit-number-possible-from-subsequences-of-two-given-arrays/
func maxKSubsequence(digits string, k int) string {

	// Total number of digits
	total := len(digits)

	if k <= 0 || k > total {
		return ""
	}

	// toRemove is the number of digits to remove, to end up with "k" digits
	// the inputs all seem to be capped at 100 digits.
	toRemove := total - k

	// Initialize empty stack
	stack := make([]byte, 0, total)

	for i := 0; i < total; i++ {
		// Look at the current digit value
		c := digits[i]

		// Look at top of the stack:
		//  - There must be something on the stack
		//  - If we still need to remove more digits, then the current "c" value must be bigger than the top of the stack to be added to the stack
		for len(stack) > 0 && toRemove > 0 && stack[len(stack)-1] < c {
			stack = stack[:len(stack)-1]
			toRemove--
		}

		// Add the current value to the stack
		// NOTE: Will be removed if lower than next value by code above
		stack = append(stack, c)
	}

	// Return the first k digits
	res := string(stack[:k])

	return res
}

func main() {
	scanner := bufio.NewScanner(os.Stdin)

	sum := 0

	for scanner.Scan() {
		line := scanner.Text()

		n, _ := strconv.Atoi(maxKSubsequence(line, 12))
		sum += n
	}

	if err := scanner.Err(); err != nil {
		fmt.Fprintln(os.Stderr, "scan error:", err)
		os.Exit(1)
	}

	fmt.Println(sum)
}
