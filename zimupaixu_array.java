class ZmArray{
    
    // 对字符数组进行排序
    public static char[] sortCharacters(char[] chars) {
        // 方法1：使用Arrays.sort
        // Arrays.sort(chars);
        // return chars;
        
        // 方法2：自定义快速排序
        quickSort(chars, 0, chars.length - 1);
        return chars;
    }
    
    private static void quickSort(char[] arr, int low, int high) {
        if (low < high) {
            int pi = partition(arr, low, high);
            quickSort(arr, low, pi - 1);
            quickSort(arr, pi + 1, high);
        }
    }
    
    private static int partition(char[] arr, int low, int high) {
        char pivot = arr[high];
        int i = low - 1;
        
        for (int j = low; j < high; j++) {
            if (arr[j] < pivot) {
                i++;
                swap(arr, i, j);
            }
        }
        swap(arr, i + 1, high);
        return i + 1;
    }
    
    private static void swap(char[] arr, int i, int j) {
        char temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }
    
    // 统计并排序字母
    public static String sortAndCountLetters(String input) {
        // 只保留字母并转换为小写
        String cleanInput = input.replaceAll("[^a-zA-Z]", "").toLowerCase();
        char[] chars = cleanInput.toCharArray();
        Arrays.sort(chars);
        
        // 统计字母频率
        StringBuilder result = new StringBuilder();
        result.append("排序后的字母: ").append(new String(chars)).append("\n");
        result.append("字母频率统计:\n");
        
        if (chars.length > 0) {
            char current = chars[0];
            int count = 1;
            
            for (int i = 1; i < chars.length; i++) {
                if (chars[i] == current) {
                    count++;
                } else {
                    result.append(current).append(": ").append(count).append("\n");
                    current = chars[i];
                    count = 1;
                }
            }
            result.append(current).append(": ").append(count);
        }
        
        return result.toString();
    }
    
    public static void main(String[] args) {
        // 示例1：字符数组排序
        char[] chars = {'z', 'c', 'a', 'm', 'b', 'x'};
        System.out.println("原始字符数组: " + new String(chars));
        System.out.println("排序后: " + new String(sortCharacters(chars)));
        
        // 示例2：字母统计和排序
        String sentence = "Hello World! Java Programming 2024";
        System.out.println("\n原始句子: " + sentence);
        System.out.println(sortAndCountLetters(sentence));
    }
}
