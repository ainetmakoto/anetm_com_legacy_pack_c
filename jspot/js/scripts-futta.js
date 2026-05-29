//---- Page Futta Java Script

    // Page-Level Demo Scripts - Tables - Use for reference -->
    $(document).ready(function() {
        $('#dataTables-example').dataTable();
    });
    // Submit Dsp Selecter -->
    function doIt(stcall,act)
    {
        document.Form.AC.value = act;
        document.Form.SC.value = stcall;
        document.Form.submit();
    }
    // Submit Auto Login Selecter -->
    function doItLogin(host,stcall,id,pass)
    {
        document.Forml.action = host;
        document.Forml.SC.value = stcall;
        document.Forml.username.value = id;
        document.Forml.password.value = pass;
        document.Forml.submit();
    }
    // Submit Center Dsp Selecter -->
    function doItCenter(stcall,act,cen)
    {
        document.Form.AC.value = act;
        document.Form.SC.value = stcall;
        document.Form.CENTER_KHN_ID.value = cen;
        document.Form.submit();
    }
    // Submit Office Dsp Selecter -->
    function doItOffice(stcall,act,off)
    {
        document.Form.AC.value = act;
        document.Form.SC.value = stcall;
        document.Form.OFFICE_KHN_ID.value = off;
        document.Form.submit();
    }
    // Submit Helper Dsp Selecter -->
    function doItHelp(stcall,act,help)
    {
        document.Form.AC.value = act;
        document.Form.SC.value = stcall;
        document.Form.HELP_KHN_ID.value = help;
        document.Form.submit();
    }
    // Submit Custmer Dsp Selecter -->
    function doItCust(stcall,act,cust)
    {
        document.Form.AC.value = act;
        document.Form.SC.value = stcall;
        document.Form.CUST_KHN_ID.value = cust;
        document.Form.submit();
    }
    // Submit Hotel Dsp Selecter -->
    function doItHotel(stcall,act,help)
    {
        document.Form.AC.value = act;
        document.Form.SC.value = stcall;
        document.Form.HOTEL_KHN_ID.value = help;
        document.Form.submit();
    }
    // Submit hotel Dsp Selecter -->
    function doIthtl(stcall,act,help)
    {
        document.Form.AC.value = act;
        document.Form.SC.value = stcall;
        document.Form.htl.value = help;
        document.Form.submit();
    }

