# Remove Duplicates from Sorted Array
https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/

<p>You are given an integer array <code>nums</code> sorted in <strong>non-decreasing order</strong>. Let <code>k</code> be the number of distinct elements in <code>nums</code>.</p>

<p>Your task is to:</p>

<ul>
	<li>Modify <code>nums</code> <a href="https://en.wikipedia.org/wiki/In-place_algorithm" target="_blank"><strong>in-place</strong></a> so that its first <code>k</code> elements contain each distinct value exactly once, in sorted order.</li>
	<li>Return <code>k</code>.</li>
</ul>

<p>Only the first <code>k</code> elements of <code>nums</code> are checked. The remaining elements can have any value, and you do not need to change the length of the array.</p>

<p><strong>Custom Judge:</strong></p>

<p>The judge will test your solution with the following code:</p>

<pre>int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i &lt; k; i++) {
    assert nums[i] == expectedNums[i];
}
</pre>

<p>If all assertions pass, then your solution will be <strong>accepted</strong>.</p>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 3 * 10<sup>4</sup></code></li>
	<li><code>-100 &lt;= nums[i] &lt;= 100</code></li>
	<li><code>nums</code> is sorted in <strong>non-decreasing</strong> order.</li>
</ul>
