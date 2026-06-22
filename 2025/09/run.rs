// use std::env;
use std::fs;
use std::collections::{HashMap};

fn main() {
    println!("testing internal functions");
    let passed_tests = test_part_b();
    if !passed_tests {
        return;
    }

    println!("Reading test.txt");
    let test_contents = fs::read_to_string("test.txt").expect("Should have been able to read test file");
    let test_input = parse(&test_contents);
    println!("len(input) = {}", test_input.len());
    let mut test_res = part_a(test_input.clone());
    println!("Part a test res: {}, expect 50", test_res);
    test_res = part_b(test_input.clone());
    println!("Part b test res: {}, expect B_RESPONSE", test_res);

    println!("Reading input.txt");
    let live_contents = fs::read_to_string("input.txt").expect("Should have been able to read input file");
    let live_input = parse(&live_contents);
    println!("len(input) = {}", live_input.len());
    let mut live_res = part_a(live_input.clone());
    println!("Part a live res: {}", live_res);
    live_res = part_b(live_input.clone());
    println!("Part b live res: {}", live_res);
}

fn parse(contents: &String) -> Vec<Vec<i64>> {
    let lines: Vec<_> = contents.trim().split("\n").collect();
    let rows: Vec<Vec<_>> = lines.iter().map(
        |x| x.split(",").map(
            |w| w.parse::<i64>().unwrap()
        ).collect()
    ).collect();
    rows
}

fn part_a(rows: Vec<Vec<i64>>) -> i64 {
    let n = rows.len();
    let print_debug_messages = n <= 10;
    let mut min_y: HashMap<i64, i64> = HashMap::new();
    let mut max_y: HashMap<i64, i64> = HashMap::new();
    for mut pt in rows {
        min_y.entry(pt[0]).and_modify(
            |y| *y = *y.min(&mut pt[1])
        ).or_insert(pt[1]);
        max_y.entry(pt[0]).and_modify(
            |y| *y = *y.max(&mut pt[1])
        ).or_insert(pt[1]);
    }
    let mut all_keys = min_y.keys().collect::<Vec<_>>();
    all_keys.sort();
    if print_debug_messages {
        println!("all_keys, {:?}", all_keys);
        println!("min_y, {:?}", min_y);
        println!("max_y, {:?}", max_y);
    }
    let mut res = 0;
    for (j, &x2) in all_keys.iter().enumerate() {
        for i in 0..j {
            let x1 = all_keys[i];
            let max_height = 1 + (max_y[x2] - min_y[x1]).abs().max(
                (max_y[x1] - min_y[x2]).abs()
            );
            if print_debug_messages {
                println!("x1 = {}, x2 = {}, max_height = {}", x1, x2, max_height);
            }
            res = res.max((x2-x1+1) * max_height);
        }
    }
    res
}


fn largest_rectangle_in_historgram(
    heights: Vec<i64>,
    x_coordinates: Vec<i64>
) -> i64 {
    let n = heights.len();
    let mut stack: Vec<usize> = Vec::with_capacity(n);
    stack.push(0);
    let mut res = heights[0];
    for j in 1..n {
        if heights[j] >= heights[stack[stack.len()-1]] {
            if heights[j] > heights[stack[stack.len()-1]] {
                stack.push(j);
            }
            continue;
        }
        while stack.len() > 0 && heights[j] < heights[stack[stack.len()-1]] {
            let last_index = stack.pop().unwrap();
            let current_max = heights[last_index] * (x_coordinates[j] - x_coordinates[last_index]);
            res = res.max(current_max);
        }
        if stack.len() == 0 || heights[j] > heights[stack[stack.len()-1]] {
            stack.push(j);
        }
    }
    let current_max = heights[stack[0]] * (x_coordinates[stack[stack.len()-1]] - x_coordinates[stack[0]] + 1);
    res = res.max(current_max);
    res
}

struct LargestRectangleInHistogramTestCase {
    heights: Vec<i64>,
    x_coordinates: Vec<i64>,
    expected: i64,
}

fn test_largest_rectangle_in_histogram() -> bool {
    let test_cases: Vec<LargestRectangleInHistogramTestCase> = vec![
        LargestRectangleInHistogramTestCase{
        /*
             #
          #  #
         ### #
        #### ##
        #######
        1234567
         */
            heights:       vec![2,3,4,3,1,5,2],
            x_coordinates: vec![1,2,3,4,5,6,7],
            expected:      9,
        },
        /*
             #
            ###
        ########
        ########
        123456789
         */
        LargestRectangleInHistogramTestCase{
            heights:       vec![2,3,4,3,2,0],
            x_coordinates: vec![1,5,6,7,8,9],
            expected:      16,
        }
    ];
    let mut all_passed = true;
    for (i, tc) in test_cases.iter().enumerate() {
        let actual = largest_rectangle_in_historgram(
            tc.heights.clone(),
            tc.x_coordinates.clone(),
        );
        if actual != tc.expected {
            println!(
                "failed test case {}: actual = {}, expected = {}",
                i,
                actual,
                tc.expected,
            );
            all_passed = false;
        }
    }
    return all_passed;
}

fn part_b(points: Vec<Vec<i64>>) -> i64 {
    let mut points = points;
    let n = points.len();
    let print_debug_messages = n <= 20;
    points.sort();
    if print_debug_messages {
        println!("{:?}", points);
    }
    
    /*
    method: repeatedly updating / generating new histograms
     012345
    0   #.#
    1#..#..
    2..#..#
    3...
    4...
    5..#.#
    6#..#.
    7   ..
    8   .##
    9   #.#
    coordinate height tuples
    ((
        (x 0)
        (coordinates (1 6))
        (coordinate_heights ((1 1) (6 1) (7 0)))
    )(
        (x 2)
        (coordinates (2 5))
        (coordinate_heights ((1 3) (6 3) (7 0)))
    )(
        (x 3)
        (coordinates (0 1 6 9))
        (coordinate_heights ((0 1) (1 4) (3 0) (5 4) (7 1) (10 0)))
    )(
        (x 4)
        (coordinates (5 8))
        (coordinate_heights ((0 2) (1 5) (3 0) (5 5) (7 2) (10 0)))
    )(
        (x 5)
        (coordinates (0 2 8 9))
        (coordinate_heights ((0 3) (1 6) (3 0) (8 3) (10 0)))
    ))
     */
    
    
}

fn test_part_b() -> bool {
    return test_largest_rectangle_in_histogram();
}