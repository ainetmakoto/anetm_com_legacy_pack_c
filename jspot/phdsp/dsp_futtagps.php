<hr>
<footer>
	<div id="footer_bnr" class="clearfix">
    	<div id="bnr_box"><img src="img/common/bnr1.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr2.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr3.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr4.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr5.jpg" width="100%" alt=""/></div>
        <div id="bnr_box"><img src="img/common/bnr6.jpg" width="100%" alt=""/></div>
    </div>
    <div id="copy">
    &copy;EASY TO FIND
    </div>
</footer>

</div><!--outline_end-->

    <script src="mmenu/jquery.mmenu.min.js"></script>
<script>
$(function() {
	$('#menu').mmenu({
		slidingSubmenus: false //入れ子のメニューをドロップダウン風にする
	});

});

$(function() {
	$('#tooltip').mmenu({
		classes: 'mm-light', //カラーテーマ変更
		position:'right', //右から開く
		zposition: 'next' //スライドさせる位置
	});
	$('a.close').click(function() {
		$(this).closest( '.mm-menu' ).trigger( 'close' );
	});
});

</script>

</body>
</html>


