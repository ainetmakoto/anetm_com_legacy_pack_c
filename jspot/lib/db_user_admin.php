<?PHP

//-----管理者リストの取得
function getUserAdminList($where_condition=null, $sort_order=null){

	$CON = DB_connect();
	
	//-----引数がある場合は条件設定
	( !is_null($where_condition)) ? $where_condition = ' WHERE '.$where_condition : $where_condition = '';
	( !is_null($sort_order))      ? $sort_order      = ' ORDER BY '.$sort_order   : $sort_order = '';
	
	$SQL = "SELECT * FROM user_admin".$where_condition.$sort_order;
	$RES = $CON->getAll($SQL, DB_FETCHMODE_ASSOC);
	
	return $RES;

}

//-----管理者データのインサート
function addUserAdminData($data){

	$CON = DB_connect();
	
	$SQL = "INSERT INTO user_admin (
				admin_id,
				login_id,
				login_pass,
				admin_name
			) VALUES (
				'',
				'".$data['login_id']."',
				'".$data['login_pass']."',
				'".$data['admin_name']."'
			)";
	
	$RES = $CON->query($SQL);
	
	//-----ラストインサートIDを取得（なんかに使うかもしれないので）
	$SQL = "SELECT LAST_INSERT_ID();";
	$RES = $CON->getOne($SQL);
	
	return $RES;
}


//-----管理者データの編集
function editUserAdminData($data){

	$CON = DB_connect();
	
	$SQL = "UPDATE 
				user_admin
			SET
				admin_login_id='".$data['login_id']."',
				admin_login_pass='".$data['login_pass']."',
				admin_name='".$data['admin_name']."'
			WHERE 
				admin_id=".$data['admin_id'];
	
	
	$RES = $CON->query($SQL);
	
	//-----AffectedRowsを取得
	$RES = $CON->affectedRows();
	
	return $RES;
}

//-----管理者データの削除
function deleteUserAdminData($admin_id){
	
	if(preg_match("/^[0-9]+$/",$admin_id)){
	
		$CON = DB_connect();
		
		$SQL = "DELETE FROM user_admin WHERE admin_id=".$admin_id." LIMIT 1";
		$RES = $CON->query($SQL);
		$RES = $CON->affectedRows();
		
		//echo $SQL;
		return $RES;
		
	}else{
		
		return 'Error';
		
	}
}

?>
