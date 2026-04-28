document.queryselector('#myform').addEventListener('submit',validatedata);
function validatedata(event){
    let v1,v2;
    v1=parseInt(document.querySelector('#t1').value)
    v2=parseInt(document.querySelector('#t2').value)
    if(v1<0 || v2<0){
        event.preventDefault();
    }
}
