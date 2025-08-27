
// Book Page Navigator

$(document).ready(function(){
    $("#revDiv").hide();
 $("#Desc").click(function(){
    $("#AddInfoDiv").hide();
    $("#revDiv").hide();
    $("#DescDiv").show();
});

$("#AddInfo").click(function(){
    $("#DescDiv").hide();
    $("#revDiv").hide();
    $("#AddInfoDiv").show();
});

$("#Rev").click(function(){
    $("#DescDiv").hide();
    $("#AddInfoDiv").hide();
    $("#revDiv").show();
});

});
