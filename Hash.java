import java.io.File;
import java.io.FileNotFoundException;
import java.util.ArrayList;
import java.util.Scanner;

public class Hash{

    private int[] bits;

    public Hash() throws FileNotFoundException{

        File appendix = new File("Appendix1.txt");

        Scanner myScanner = new Scanner(appendix);

        this.bits = new int[32];
        
        for (int i = 0; i < 32; i++) {

        String hexString = myScanner.nextLine().trim();

        // Convert the last 8 hex characters to an unsigned 32-bit integer
            String lastEightHexDigits = hexString.substring(hexString.length() - 8);
            
            int decimalValue = Integer.parseUnsignedInt(lastEightHexDigits, 16);
            bits[i] = decimalValue;
        }
        myScanner.close();

    }

    public void hashMethod(int k){
        int finalNumber = 0;
        int number = k;

        for (int i = 0; i < bits.length; i++) {
            int aNumber = bits[i];
            int bitnumber = aNumber&number;
            // System.out.println(bitnumber);
            int leastSignificantBit = bitnumber&1;

            finalNumber |= (leastSignificantBit << i);

            // System.out.println(finalNumber);

            

        }
        System.out.println(String.format("%08X", finalNumber));


    }
    
    public static void main(String[] args) throws FileNotFoundException {
        
        Scanner mySystemScanner = new Scanner(System.in);
        Hash hashFunction = new Hash();

        while (mySystemScanner.hasNextLine()){
            String hexString = mySystemScanner.nextLine();
            String lastEightHexDigits = hexString.substring(hexString.length() - 8);
            int initNumber = Integer.parseUnsignedInt(lastEightHexDigits,16);
            hashFunction.hashMethod(initNumber);
            
        }

        mySystemScanner.close();

    }
}