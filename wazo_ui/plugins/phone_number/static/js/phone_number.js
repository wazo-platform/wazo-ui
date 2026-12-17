function selectMainPhoneNumber(uuid) {
    let url = document.URL+'/select_main_number';
    let body = {number_uuid: uuid};
    $.ajax({
        url: url,
        type: 'POST',
        contentType: 'application/json',
        data: JSON.stringify(body),
        success: function(data) {
            location.reload();
        },
        error: function(data) {
            setTimeout(function() {
                console.log('There is some error, please reload');
                location.reload();
            }, 4000);
        }
    });
}
