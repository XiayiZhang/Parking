import java.util.Arrays;
import java.util.Collections;

class Zm {
    
    // 方法1：对字符串数组进行字母排序
    public static String[] sortAlphabetically(String[] words) {
        Arrays.sort(words);
        return words;
    }
    
    // 方法2：降序排序
    public static String[] sortAlphabeticallyDesc(String[] words) {
        Arrays.sort(words, Collections.reverseOrder());
        return words;
    }
    
    // 方法3：对单个字符串的字符进行排序
    public static String sortStringCharacters(String input) {
        char[] chars = input.toLowerCase().toCharArray();
        Arrays.sort(chars);
        return new String(chars);
    }
    
    public static void main(String[] args) {
        // 示例1：单词排序
        String[] words = {"banana", "apple", "cherry", "date"};
        System.out.println("原始数组: " + Arrays.toString(words));
        
        String[] sortedWords = sortAlphabetically(words);
        System.out.println("升序排序: " + Arrays.toString(sortedWords));
        
        // 示例2：字符排序
        String text = "programming";
        String sortedText = sortStringCharacters(text);
        System.out.println("\n原始字符串: " + text);
        System.out.println("字符排序后: " + sortedText);
    }
}
