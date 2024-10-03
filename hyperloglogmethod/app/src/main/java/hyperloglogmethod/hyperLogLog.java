package hyperloglogmethod;
import java.util.concurrent.ConcurrentHashMap;
import java.io.FileNotFoundException;
import java.io.File;
import java.util.Scanner;

public class hyperLogLog {
    
    public static void main(String[] args) throws FileNotFoundException {
        
        if("HyperLogLogQualityTest".equals(args[0])){

            // Hashing and p functions test
            Hash hashing = new Hash();

            hashing.computeHashing();
            ConcurrentHashMap<Integer,Integer> map = hashing.getMap();
            for (Integer number : map.keySet()) {
                System.out.println(number + " " + map.get(number));
                }
            
        }   
            
           
        


        if("hyperLogLog".equals(args[0])){

        // registers creation
            // File myFile = new File("hyperloglogmethod/app/src/main/java/hyperloglogmethod/inputRegisters.txt");
            Scanner mySystemScanner = new Scanner(System.in);

            Registers r = new Registers();
                while (mySystemScanner.hasNextLine()) {
                    int n = Integer.parseInt(mySystemScanner.nextLine());
                    r.registers(n);
                }

            int[] m = r.getM();
    
            for (int i : m) {
                System.out.println(i);  
            }
    
            mySystemScanner.close();

        }
        
    }
}
