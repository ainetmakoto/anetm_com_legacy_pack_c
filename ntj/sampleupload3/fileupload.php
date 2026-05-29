<?php
$updir_path = "./upload/";  // (3)
$file_name = $_FILES['upfile']['name'];  // (4)
print $file_name;
if (file upload is successful){
	//ouput 'success' inside <div id="status">
	print '<div id="status">success</div>';
	//then output your message
	print '<div id="message">Your file success message</div>'
}else{
	//ouput 'error' inside <div id="status">
	print '<div id="status">error</div>';
	print '<div id="message">File Upload error message</div>'
}

?>
