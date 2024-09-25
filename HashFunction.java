import java.io.File;
import java.io.FileNotFoundException;
import java.util.Scanner;

public class HashFunction{

public static void Main(String[] args) throws FileNotFoundException {
    File appendix = new File("Appendix1.txt");
    Scanner sc = new Scanner(appendix);

    int[] bits = new int[32];
    
    for (int i = 0; i < 32; i++) {
        String hexString = sc.nextLine();
        int decimalValue = Integer.parseInt(hexString, 16);
        bits[i] = decimalValue;
    }

    System.out.println(bits);

    sc.close();
}
}