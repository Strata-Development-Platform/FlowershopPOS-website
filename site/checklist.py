"""Independent demo exercises. Keep their sequence aligned with the printable sheet."""
from html import escape

TASKS = [
    ('sympathy', 'Timed sympathy order',
     'Use a different buyer and recipient. The chapel service begins at 10 a.m. Enter a 9:30 a.m. delivery deadline and a short card message.',
     'The ticket shows the chapel, recipient and 9:30 deadline. The card carries the message without private delivery instructions.',
     'take-order', 2),
    ('account', 'House account balance',
     'Start with a $300 invoice. Record a $100 payment and apply a $25 credit in a practice account. Preview the next statement.',
     'The statement shows $175 due. Trace the payment and the credit separately in the ledger.',
     'house-accounts', 7),
    ('wedding', 'Future wedding',
     'Find a $2,000 wedding proposal with a $500 deposit in the old records. Ask the vendor to show the same event after a practice import.',
     'The date matches and the deposit appears once. The couple owes $1,500. Nobody charges the card again.',
     'proposal-payments', 8),
    ('web', 'Online order',
     'Choose a Deluxe arrangement and add a card message in a sample checkout. Ask to see the order after the florist accepts it.',
     'Find one ticket with the selected size, correct card message and full total. The original payment appears once.',
     'web-orders', None),
    ('retry', 'Delivery exception',
     'The office is closed. Have the driver record the failed attempt, then reassign the stop for a second visit.',
     'Look up the delivery at the counter. Can you see the first attempt and the completed handoff, including the proof?',
     'delivery-reports', 4),
    ('export', 'Taking your records with you',
     'Ask for an export of fictional invoices and payments. Choose an unpaid invoice and a partially paid one.',
     'Match each payment to its invoice by reference. Check the open balances and identify any records that need a separate archive.',
     'backup-restore', None),
]


def checklist():
    rows = []
    for number, (key, title, task, expected, guide, stage) in enumerate(TASKS, 1):
        if stage is not None:
            example = f'<a class="link" href="demo.html" data-tour="{stage}">See the sample screen</a>'
        elif key == 'web':
            example = '<a class="link" href="storefront.html#review">View the sample ticket</a>'
        else:
            example = '<a class="link" href="migration.html#records">Check the import scope</a>'
        marks = ''.join(f'''<label><span data-vendor="{i}">System {i}</span>
          <select aria-describedby="test-{key}" data-system="{i}">
            <option value="">Unrated</option><option>Shown</option><option>Verify later</option>
            <option>Gap</option><option>Doesn’t apply</option>
          </select></label>''' for i in range(1, 4))
        rows.append(f'''<article id="{key}" class="exercise">
          <div><p class="eyebrow">Test {number} of 6</p>
            <h2 id="test-{key}">{escape(title)}</h2><p>{escape(task)}</p>
            <details class="faq-answer"><summary>What should I check?</summary><p>{escape(expected)}</p></details>
            <div class="actions">{example}<a class="link" href="manual.html#{guide}">Read the steps</a></div>
          </div>
          <div class="ratings">{marks}</div>
        </article>''')
    return ''.join(rows)
