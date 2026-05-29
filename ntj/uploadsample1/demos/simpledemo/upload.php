<?php
	// Work-around for setting up a session because Flash Player doesn't send the cookies
	if (isset($_POST["PHPSESSID"])) {
		session_id($_POST["PHPSESSID"]);
	}
	session_start();

	// The Demos don't save files
	$upload_path = "./upload/";
 
	// Handle the upload
	if (!move_uploaded_file($_FILES["Filedata"]["tmp_name"],
	     $upload_path . $_FILES["Filedata"]["name"])) {
	//     header("HTTP/1.0 500 Internal Server Error");
		//print "file upload NG!";
	}else{
		//print "file upload OK!";
	
	}

	exit(0);
?>