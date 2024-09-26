package SetMethod;

import java.util.Scanner;
import java.util.HashSet;

public class SetMethod{
    public static void main(String[] args) {
        int[] input = readData();
        int output = countDistinct(input);
        System.out.println(output);
    }

    public static int countDistinct(int[] n){
        HashSet<Integer> set = new HashSet<>();
        for (int i = 0; i < n.length; i++) {
            set.add(n[i]);
        }
        return set.size();

    }

    public static int[] readData() {
    Scanner s = new Scanner(System.in);
    int[] x = null;
    try {
        int n = s.nextInt();
        x = new int[n];
        for (int i = 0; i < n; ++i) {
            x[i] = s.nextInt();
        }    
    }
    finally {
        s.close();
    }
    return x;
}
}