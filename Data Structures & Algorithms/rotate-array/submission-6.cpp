class Solution {
public:
    void rotate(vector<int>& nums, int k) {
        // Time: O(n/2)+O(k/2)+O(n-k/2) -> O(n)
        // Space: O(1)

        // Edge case: Size of array = 0 or k = 0
        if (nums.size() == 0 || k == 0) {
            return;
        }

        // Edge case: k > size of array
        if (k > nums.size()) {
            k = k % nums.size();
        }

        // Reverse the whole array -> O(n/2)
        reverse(nums.begin(), nums.end());

        // Reverse from 0 to k -> O(k/2)
        reverse(nums.begin(), nums.begin() + k);

        // Reverse from k+1 to end -> O(n-k/2)
        reverse(nums.begin() + k, nums.end());
    }
};