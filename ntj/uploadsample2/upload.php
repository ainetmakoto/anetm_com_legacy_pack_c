<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=Shift_JIS">
<title>upload.php</title>
</head>
<body>
<?php
$updir_path = "./upload/";  // (3)
$file_name = $_FILES['upfile']['name'];  // (4)
if (move_uploaded_file($_FILES['upfile']['tmp_name'], $updir_path.$file_name)){  // (5)
    print("ファイルのアップロードに成功しました。");
	//ouput 'success' inside <div id="status">
	print '<div id="status">success</div>';
	//then output your message
	print '<div id="message">Your file success message</div>'
}
else {
    print("ファイルのアップロードに失敗しました。");
    print($_FILES['upfile']['error']);  // (6)
	print '<div id="status">error</div>';
	print '<div id="message">File Upload error message</div>'
}

  
?>
</body>
</html>
