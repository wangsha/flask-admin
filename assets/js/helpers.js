(function() {
    window.faHelpers = {
        // A simple confirm() wrapper
        safeConfirm: function(msg) {
            try {
                return confirm(msg) ? true : false;
            } catch (e) {
                return false;
            }
        }
    };

    document.addEventListener('click', function(event) {
        var confirmTarget = event.target.closest('[data-confirm]');
        if (confirmTarget) {
            if (!window.faHelpers.safeConfirm(confirmTarget.getAttribute('data-confirm'))) {
                event.preventDefault();
                event.stopImmediatePropagation();
                return;
            }
        }

        var actionTarget = event.target.closest('[data-action]');
        if (actionTarget && window.modelActions) {
            event.preventDefault();
            window.modelActions.execute(actionTarget.getAttribute('data-action'));
            return;
        }

        var inlineTarget = event.target.closest('[data-add-inline-field]');
        if (inlineTarget && window.faForm) {
            event.preventDefault();
            window.faForm.addInlineField(inlineTarget, inlineTarget.getAttribute('data-add-inline-field'));
            return;
        }

        var preventTarget = event.target.closest('[data-prevent-default]');
        if (preventTarget) {
            event.preventDefault();
        }
    });
})();
