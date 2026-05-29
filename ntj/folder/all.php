<?php

$htmlbody .= "<!DOCTYPE html PUBLIC \"-//W3C//DTD XHTML 1.0 Strict//EN\" \"http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd\">\n";
$htmlbody .= "<html>\n";
$htmlbody .= "<head>\n";
//$htmlbody .= "	<title>Destroydrop &raquo; Javascripts &raquo; Tree</title>\n";
$htmlbody .= "	<title>Tree サンプル</title>\n";
$htmlbody .= "	<link rel=\"StyleSheet\" href=\"dtree.css\" type=\"text/css\" />\n";
$htmlbody .= "	<script type=\"text/javascript\" src=\"dtree.js\"></script>\n";
$htmlbody .= "</head>\n";
$htmlbody .= "<body>\n";
//$htmlbody .= "<h1><a href=\"/\">Destroydrop</a> &raquo; <a href=\"/javascripts/\">Javascripts</a> &raquo; <a href=\"/javascripts/tree/\">Tree</a></h1>\n";
//$htmlbody .= "<h2>Example</h2>\n";
$htmlbody .= "<div class=\"dtree\">\n";
$htmlbody .= "	<p><a href=\"javascript: d.openAll();\">open all</a> | <a href=\"javascript: d.closeAll();\">close all</a></p>\n";
$htmlbody .= "	<script type=\"text/javascript\">\n";
$htmlbody .= "		<!--\n";
$htmlbody .= "		d = new dTree('d');\n";
$htmlbody .= "		d.add(0,-1,'My example tree');\n";
$htmlbody .= "		d.add(1,0,'Node 1','example01.html');\n";
$htmlbody .= "		d.add(2,0,'Node 2','example01.html');\n";
$htmlbody .= "		d.add(3,1,'Node 1.1','example01.html');\n";
$htmlbody .= "		d.add(4,0,'Node 3','example01.html');\n";
$htmlbody .= "		d.add(5,3,'Node 1.1.1','example01.html');\n";
$htmlbody .= "		d.add(6,5,'Node 1.1.1.1','example01.html');\n";
$htmlbody .= "		d.add(7,0,'Node 4','example01.html');\n";
$htmlbody .= "		d.add(8,1,'Node 1.2','example01.html');\n";
$htmlbody .= "		d.add(9,0,'My Pictures','example01.html','Pictures I\'ve taken over the years','','','img/imgfolder.gif');\n";
$htmlbody .= "		d.add(10,9,'The trip to Iceland','example01.html','Pictures of Gullfoss and Geysir');\n";
$htmlbody .= "		d.add(11,9,'Mom\'s birthday','example01.html');\n";
$htmlbody .= "		d.add(12,0,'Recycle Bin','example01.html','','','img/trash.gif');\n";
$htmlbody .= "		document.write(d);\n";
$htmlbody .= "		//-->\n";
$htmlbody .= "	</script>\n";
$htmlbody .= "</div>\n";
$htmlbody .= "</body>\n";
$htmlbody .= "</html>\n";


///////////////////////////////////////////////////////////////////////////
//出力

$htmldatas .= $htmlbody;
echo $htmldatas ;

?>
