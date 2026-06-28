def create_batches(tasks, batch_size):

    batches = []

    for i in range(0, len(tasks), batch_size):

        batches.append(tasks[i:i+batch_size])

    return batches