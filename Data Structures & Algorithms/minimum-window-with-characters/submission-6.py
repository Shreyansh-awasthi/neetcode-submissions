class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s or len(s) < len(t):
            return ""
        
        target_counts = {}
        for char in t:
            target_counts[char] = target_counts.get(char, 0) + 1
            
        required = len(target_counts)
        formed = 0
        window_counts = {}
        
        left = 0
        min_len = float("inf")
        min_start = 0
        
        for right, char in enumerate(s):
            window_counts[char] = window_counts.get(char, 0) + 1
            
            if char in target_counts and window_counts[char] == target_counts[char]:
                formed += 1
                
            while left <= right and formed == required:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_start = left
                    
                left_char = s[left]
                window_counts[left_char] -= 1
                if left_char in target_counts and window_counts[left_char] < target_counts[left_char]:
                    formed -= 1
                    
                left += 1
                
        return "" if min_len == float("inf") else s[min_start : min_start + min_len]
