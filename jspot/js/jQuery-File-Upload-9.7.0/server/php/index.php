<?php
/*
 * jQuery File Upload Plugin PHP Example 5.14
 * https://github.com/blueimp/jQuery-File-Upload
 *
 * Copyright 2010, Sebastian Tschan
 * https://blueimp.net
 *
 * Licensed under the MIT license:
 * http://www.opensource.org/licenses/MIT
 */

error_reporting(E_ALL | E_STRICT);

require('UploadHandler.php');

ini_set("memory_limit","256M");
ini_set("post_max_size","50M");
ini_set("upload_max_filesize","50M");


$options=array(
  'upload_dir' => '/home/refone.net/secure/public_html/koumu/'.$_POST['file_dir'].'/',
  'upload_url' => 'https://secure.refone.net/koumu/'.$_POST['file_dir'].'/',
  'max_width'  => 4096,
  'max_height' => 4096,
  'min_width'  => 40,
  'min_height' => 40,
  'accept_file_types' => '/\.(gif|jpe?g|png)$/i',
  'mkdir_mode' => 0755,
  'max_file_size' => 20 * 1024 * 1024,
  'image_versions' => array(
        '' => array(
            'auto_orient' => true,
			'max_width' => 800,
            'max_height' => 800,
            'jpeg_quality' => 80
        )
    )
);

//$upload_handler = new UploadHandler();
$upload_handler = new UploadHandler($options);