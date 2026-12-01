# Decode Ways
https://leetcode.com/problems/decode-ways/description/

<p>You have intercepted a secret message encoded as a string of numbers. The message is <strong>decoded</strong> via the following mapping:</p>

<p><code>"1" -&gt; 'A'<br>
"2" -&gt; 'B'<br>
...<br>
"25" -&gt; 'Y'<br>
"26" -&gt; 'Z'</code></p>

<p>However, while decoding the message, you realize that there are many different ways you can decode the message because some codes are contained in other codes (<code>"2"</code> and <code>"5"</code> vs <code>"25"</code>).</p>

<p>For example, <code>"11106"</code> can be decoded into:</p>

<ul>
	<li><code>"AAJF"</code> with the grouping <code>(1, 1, 10, 6)</code></li>
	<li><code>"KJF"</code> with the grouping <code>(11, 10, 6)</code></li>
	<li>The grouping <code>(1, 11, 06)</code> is invalid because <code>"06"</code> is not a valid code (only <code>"6"</code> is valid).</li>
</ul>

<p>Note: there may be strings that are impossible to decode.<br>
<br>
Given a string s containing only digits, return the <strong>number of ways</strong> to <strong>decode</strong> it. If the entire string cannot be decoded in any valid way, return <code>0</code>.</p>

<p>The test cases are generated so that the answer fits in a <strong>32-bit</strong> integer.</p>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 100</code></li>
	<li><code>s</code> contains only digits and may contain leading zero(s).</li>
</ul>
