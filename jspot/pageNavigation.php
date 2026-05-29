        <!-- Navigation -->
        <nav class="navbar navbar-default navbar-static-top" role="navigation" style="margin-bottom: 0">
            <div class="navbar-header">
                <button type="button" class="navbar-toggle" data-toggle="collapse" data-target=".navbar-collapse">
                    <span class="sr-only">Toggle navigation</span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                    <span class="icon-bar"></span>
                </button>
                <a class="navbar-brand" href="mm.php?SC=dsp_helptop&<?PHP echo $linkdelimiter;?>"><img src="<?PHP print 'upimg/' . '0000000001' .'/' .$jspot_khn_id .'/'. trim($login_jspotpict)  ;?>" height="40"><span class="brand-title-branch"><i class="fa fa-tags fa-fw"></i><?PHP print $login_jspotname;?>ホテルコントロールパネル</span><span class="brand-title-branch"><i class="fa fa-tags fa-fw"></i>email:<?PHP print  $login_jspotemail;?></span></a>
            </div>
            <!-- /.navbar-header -->

            <ul class="nav navbar-top-links navbar-right">

<!-- 20171130 -->                
<!--
                <li><a href="mm.php?SC=dsp_helplistyoyaku&helprepflg=0&<?PHP echo $linkdelimiter;?>" class="text-primary"><i class="fa fa-meh-o fa-fw fa-lg"></i>未回答 <span class="badge badge-primary"><?PHP print $NOTIFI_C1_MIKAI;?></span></a></li>
                <li><a href="mm.php?SC=dsp_helplistyoyaku&helprepflg=1&<?PHP echo $linkdelimiter;?>" class="text-success"><i class="fa fa-smile-o fa-fw fa-lg"></i>空き <span class="badge badge-success"><?PHP print $NOTIFI_C1_HATARAKERU;?></span></a></li>
                <li><a href="mm.php?SC=dsp_helplistyoyaku&helprepflg=2&<?PHP echo $linkdelimiter;?>" class="text-danger"><i class="fa fa-frown-o fa-fw fa-lg"></i>本日予約 <span class="badge badge-danger"><?PHP print $NOTIFI_C1_HATARAKENAI;?></span></a></li>
-->
<!-- 20171130 -->                

                <li class="dropdown">
                    <a class="dropdown-toggle" data-toggle="dropdown" href="#">
                        <i class="fa fa-user fa-fw"></i> <?PHP print $admin_name;?> <i class="fa fa-caret-down"></i>
                    </a>
                    <ul class="dropdown-menu dropdown-user">
                        <li><a href="logout.php?action=logout&<?PHP echo $linkdelimiter;?>"><i class="fa fa-sign-out fa-fw"></i> Logout</a></li>
                    </ul>
                    <!-- /.dropdown-user -->
                </li>
                <!-- /.dropdown -->
            </ul>
            <!-- /.navbar-top-links -->

            <div class="navbar-default sidebar" role="navigation">
                <div class="sidebar-nav navbar-collapse">
                    <ul class="nav" id="side-menu">
                    
                        <li><a href="mm.php?SC=dsp_helptop&<?PHP echo $linkdelimiter;?>"><i class="fa fa-home fa-fw"></i>ホテルTOP</a></li>

<!--                        
                        <li><a href="mm.php?SC=dsp_jspotreservlist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-calendar fa-fw"></i>予約一覧</a></li>
-->                        
                        <li><a href="mm.php?SC=dsp_jspotsvstimelist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-user fa-fw"></i>サービス登録</a></li>

                        <li><a href="mm.php?SC=dsp_jspotsvstypelist&<?PHP echo $linkdelimiter;?>"><i class="fa fa-users fa-fw"></i>タイプ登録</a></li>

                        
                    </ul>
                </div>
                <!-- /.sidebar-collapse -->
            </div>
            <!-- /.navbar-static-side -->
        </nav>
