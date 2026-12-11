package com.infosys;

import java.sql.Array;
import java.util.Arrays;

public class Main {

    public static int add(int a, int b) {
        return a + b;
    }

    public static double add(int a, double v) {
        return a + v;
    }

    public static void main(String[] args) {
        int[] arr = {1, 2, 3};
        System.out.println(arr);
        String s = Arrays.toString(arr);
        System.out.println(s);
    }
}