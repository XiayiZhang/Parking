class ZmMaopao {
    
    // 冒泡
    public static String[] bubbleSortAlphabetically(String[] arr) {
        int n = arr.length;
        for (int i = 0; i < n - 1; i++) {
            for (int j = 0; j < n - i - 1; j++) {
                if (arr[j].compareTo(arr[j + 1]) > 0) {
                    // 交换
                    String temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                }
            }
        }
        return arr;
    }
    
    // 选择
    public static String[] selectionSortAlphabetically(String[] arr) {
        int n = arr.length;
        
        for (int i = 0; i < n - 1; i++) {
            int minIndex = i;
            for (int j = i + 1; j < n; j++) {
                if (arr[j].compareTo(arr[minIndex]) < 0) {
                    minIndex = j;
                }
            }
            
            // 交换
            String temp = arr[minIndex];
            arr[minIndex] = arr[i];
            arr[i] = temp;
        }
        return arr;
    }
    
    public static void main(String[] args) {
        String[] fruits = {"orange", "mango", "kiwi", "apple", "banana","lemon"};
        
        System.out.println("before:");
        printArray(fruits);
        
        //冒泡
        String[] bubbleSorted = bubbleSortAlphabetically(fruits.clone());
        System.out.println("\nMaopaoResult:");
        printArray(bubbleSorted);
        
//选择
        String[] selectionSorted = selectionSortAlphabetically(fruits.clone());
        System.out.println("\nXuanzeResult:");
        printArray(selectionSorted);
    }
    
    private static void printArray(String[] arr) {
        for (String s : arr) {
            System.out.print(s + " ");
        }
        System.out.println();
    }
}
