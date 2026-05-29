<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=Shift_JIS">
<title>upload.php</title>
</head>
<body>
<?php
$upload_path = "./upload/";
 
// Handle the upload
if (!move_uploaded_file($_FILES["Filedata"]["tmp_name"],
     $upload_path . $_FILES["Filedata"]["name"])) {
//     header("HTTP/1.0 500 Internal Server Error");
	print "file upload NG!";
}else{
	print "file upload OK!";

}

?>
</body>
</html>
