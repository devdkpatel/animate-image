<?php
// Define paths (optional if static in Python script)
$pythonScript = "/opt/lampp/htdocs/sample/maker.py";

// Run the Python script (make sure it has executable permissions if needed)
$output = shell_exec("/usr/bin/python3 $pythonScript 2>&1");

// Show output (for debugging)
echo "<pre>$output</pre>";
?>
