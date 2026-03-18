import java.util.*;

public class Subsets{
    public static void main(String[] args) {
        ArrayList<Integer> list = new ArrayList<>();

        Scanner in = new Scanner(System.in);

        int arr[] = new int[in.nextInt()];
        for (int o = 0; o < arr.length; o++) {
            arr[o] = in.nextInt();
        }

        for (int i = 0; i < arr.length; i++) {
            int j = list.size();
            int e = arr[i];
            while (j >= 0 && !list.isEmpty()) {
                j--;
                if(j<0) break;
                int x = list != null && j < list.size() && j >= 0 ? list.get(j) : 0;
                if (j >= 0 && j < list.size() && notFound(list, x + e))
                    list.set(j, x + e);
                if (!list.isEmpty() && notFound(list, x))
                    list.add(x);
            }
            if(notFound(list, e))
            list.add(e);

        }

        System.out.println(list.toString());
    }
    public static boolean notFound(ArrayList<Integer> list, int x) {
        for (int i = 0; i < list.size(); i++) {
            if (list.get(i) == x)
                return false;
        }
        return true;
    }
}
